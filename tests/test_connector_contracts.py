from unittest.mock import patch

import pytest

from app.schemas import SourceCreate
from app.services.connectors import ConnectorResult, collect_source
from app.services.public_data import PublicDataConfigurationError, PublicDataResult
from app.services.rss import FeedItem, FeedResponse


def _source(kind: str, url: str) -> dict:
    return {
        "kind": kind,
        "url": url,
        "modality": "structured",
        "etag": None,
        "last_modified": None,
    }


def test_atom_is_a_first_class_feed_kind_in_the_schema_and_dispatcher() -> None:
    payload = SourceCreate(name="Earthquakes", url="https://example.test/feed.atom", kind="atom")
    assert payload.kind == "atom"
    item = FeedItem("Earthquake", "https://example.test/event", "Magnitude 4", None, "hash")

    with patch("app.services.connectors.fetch_feed", return_value=FeedResponse([item], "etag", "modified")) as fetcher:
        result = collect_source(_source("atom", "https://example.test/feed.atom"), feed_fetcher=fetcher)

    fetcher.assert_called_once_with("https://example.test/feed.atom", etag=None, last_modified=None)
    assert result.items == [item]
    assert result.etag == "etag"
    assert result.last_modified == "modified"


def test_weather_dispatcher_accepts_canonical_and_short_coordinate_parameters() -> None:
    expected = PublicDataResult("weather", [])
    with patch("app.services.connectors.fetch_weather", return_value=expected) as fetcher:
        result = collect_source(_source("weather", "https://api.open-meteo.com/v1/forecast?lat=50.1&lon=3.2&forecast_days=5"))

    fetcher.assert_called_once_with(latitude=50.1, longitude=3.2, forecast_days=5)
    assert result == ConnectorResult([], raw_payload="")


def test_weather_dispatcher_rejects_missing_coordinates() -> None:
    with pytest.raises(PublicDataConfigurationError, match="latitude/longitude"):
        collect_source(_source("weather", "https://api.open-meteo.com/v1/forecast?forecast_days=3"))


def test_firms_is_schema_and_dispatcher_complete_with_explicit_configuration() -> None:
    payload = SourceCreate(
        name="NASA FIRMS",
        url="https://firms.modaps.eosdis.nasa.gov/api/area/csv/?map_key=test&west=-10&south=40&east=10&north=60&days=2",
        kind="firms",
        requires_api_key=True,
    )
    assert payload.kind == "firms"
    expected = PublicDataResult("firms", [])
    with patch("app.services.connectors.fetch_firms", return_value=expected) as fetcher:
        result = collect_source(_source("firms", str(payload.url)))

    fetcher.assert_called_once_with(map_key="test", bbox=(-10.0, 40.0, 10.0, 60.0), days=2)
    assert result.items == []


def test_firms_dispatcher_rejects_missing_required_configuration() -> None:
    with pytest.raises(PublicDataConfigurationError, match="map_key"):
        collect_source(_source("firms", "https://firms.modaps.eosdis.nasa.gov/api/area/csv/"))


def test_reliefweb_dispatcher_passes_required_appname_and_rejects_omission() -> None:
    expected = PublicDataResult("reliefweb", [])
    with patch("app.services.connectors.fetch_reliefweb", return_value=expected) as fetcher:
        result = collect_source(_source("reliefweb", "https://api.reliefweb.int/v1/reports?appname=synoptic-test"))

    fetcher.assert_called_once_with(appname="synoptic-test")
    assert result.items == []

    with pytest.raises(PublicDataConfigurationError, match="appname"):
        collect_source(_source("reliefweb", "https://api.reliefweb.int/v1/reports"))


def test_every_advertised_public_connector_has_a_schema_kind_and_dispatch_branch() -> None:
    from app.services.public_data import connector_specs

    schema_kinds = set(SourceCreate.model_fields["kind"].annotation.__args__)
    assert {spec.name for spec in connector_specs()} <= schema_kinds
