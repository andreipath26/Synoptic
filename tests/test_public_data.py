from datetime import datetime, timezone

import httpx
import pytest

from app.services.public_data import (
    PublicDataConfigurationError,
    connector_specs,
    fetch_firms,
    fetch_gdacs,
    fetch_reliefweb,
    fetch_usgs,
    fetch_weather,
    normalize_firms_csv,
    normalize_gdacs,
    normalize_reliefweb,
    normalize_usgs,
    normalize_weather,
)


class _Response:
    def __init__(self, payload=None, *, text="", url="https://example.test/data"):
        self._payload = payload
        self.text = text
        self.url = url

    def raise_for_status(self):
        return None

    def json(self):
        return self._payload


def test_specs_make_free_and_key_requirements_explicit():
    specs = {spec.name: spec for spec in connector_specs()}
    assert specs["gdacs"].works_without_credentials is True
    assert specs["usgs"].works_without_credentials is True
    assert specs["weather"].works_without_credentials is True
    assert specs["reliefweb"].required_free_credentials == ("appname",)
    assert specs["firms"].required_free_credentials == ("map_key",)
    assert all(spec.free_first for spec in specs.values())


def test_gdacs_geojson_is_normalized_with_location_and_provenance():
    items = normalize_gdacs({
        "type": "FeatureCollection",
        "features": [{
            "type": "Feature",
            "id": "gdacs-1",
            "geometry": {"type": "Point", "coordinates": [23.7, 37.9]},
            "properties": {
                "eventid": 123,
                "eventtype": "EQ",
                "name": "Example earthquake",
                "countrycode": "GR",
                "alertlevel": "orange",
            },
        }],
    })
    assert len(items) == 1
    assert items[0].connector == "gdacs"
    assert items[0].latitude == 37.9
    assert items[0].longitude == 23.7
    assert items[0].country_codes == ["GR"]
    assert items[0].properties["alertlevel"] == "orange"


def test_gdacs_fetch_uses_documented_free_endpoint_and_normalizes_response():
    calls = []

    def get(url, **kwargs):
        calls.append((url, kwargs))
        return _Response({"features": []}, url=url)

    result = fetch_gdacs(params={"eventlist": "EQ", "alertlevel": "red"}, request_get=get)
    assert result.connector == "gdacs"
    assert result.items == []
    assert calls[0][0].endswith("/gdacsapi/api/events/geteventlist/SEARCH")
    assert calls[0][1]["params"]["eventlist"] == "EQ"


def test_usgs_geojson_is_normalized_and_epoch_time_is_iso8601():
    items = normalize_usgs({
        "type": "FeatureCollection",
        "features": [{
            "type": "Feature",
            "id": "us-test",
            "geometry": {"type": "Point", "coordinates": [-122.7, 38.1, 4.2]},
            "properties": {
                "title": "M 4.2 - 3 km NW of Example",
                "place": "3 km NW of Example",
                "time": 0,
                "url": "https://earthquake.usgs.gov/earthquakes/eventpage/us-test",
                "mag": 4.2,
            },
        }],
    })
    assert items[0].category == "earthquake"
    assert items[0].latitude == 38.1
    assert items[0].longitude == -122.7
    assert items[0].published_at == datetime.fromtimestamp(0, timezone.utc).isoformat()
    assert items[0].properties["mag"] == 4.2


def test_usgs_fetch_is_keyless():
    def get(url, **kwargs):
        assert "earthquake.usgs.gov" in url
        return _Response({"features": []}, url=url)

    result = fetch_usgs(request_get=get)
    assert result.credentials_required == ()


def test_reliefweb_requires_free_appname_and_normalizes_reports():
    with pytest.raises(PublicDataConfigurationError, match="appname"):
        fetch_reliefweb(appname=None, request_get=lambda *_args, **_kwargs: None)

    payload = {"data": [{
        "id": "r-1",
        "fields": {
            "title": "Situation report",
            "date": {"created": "2027-01-01T10:00:00+00:00"},
            "url_alias": "https://reliefweb.int/report/example/situation-report",
            "primary_country": {"iso3": "BGD", "name": "Bangladesh"},
            "source": [{"name": "Example NGO"}],
            "body": "Flood response update.",
        },
    }]}
    items = normalize_reliefweb(payload)
    assert items[0].country_codes == ["BGD"]
    assert items[0].source_name == "Example NGO"
    assert items[0].published_at.startswith("2027-01-01")


def test_reliefweb_fetch_passes_appname_without_making_paid_credentials_implicit():
    captured = {}

    def get(url, **kwargs):
        captured.update(url=url, kwargs=kwargs)
        return _Response({"data": []}, url=url)

    result = fetch_reliefweb(appname="synoptic-dev", request_get=get)
    assert captured["kwargs"]["params"]["appname"] == "synoptic-dev"
    assert result.credentials_required == ("appname",)


def test_firms_requires_free_map_key_and_normalizes_csv_points():
    with pytest.raises(PublicDataConfigurationError, match="MAP_KEY"):
        fetch_firms(map_key=None, request_get=lambda *_args, **_kwargs: None)

    csv_payload = "latitude,longitude,acq_date,acq_time,satellite,instrument,confidence,frp\n51.5,-0.1,2027-01-01,1234,NOAA-20,VIIRS,high,12.4\n"
    items = normalize_firms_csv(csv_payload)
    assert len(items) == 1
    assert items[0].latitude == 51.5
    assert items[0].longitude == -0.1
    assert items[0].published_at == "2027-01-01T12:34:00+00:00"
    assert items[0].properties["confidence"] == "high"


def test_firms_fetch_requires_key_in_url_and_returns_credential_metadata():
    captured = {}

    def get(url, **kwargs):
        captured["url"] = url
        return _Response(text="latitude,longitude\n1,2\n", url=url)

    result = fetch_firms(map_key="free-key", bbox=(-10, -5, 10, 5), days=2, request_get=get)
    assert "/free-key/VIIRS_SNPP_NRT/-10,-5,10,5/2" in captured["url"]
    assert result.credentials_required == ("map_key",)


def test_weather_normalizes_current_and_hourly_without_credentials():
    payload = {
        "latitude": 48.1,
        "longitude": 11.6,
        "current": {"time": "2027-01-01T12:00", "temperature_2m": 4.5, "wind_speed_10m": 9.0},
        "hourly": {"time": ["2027-01-01T13:00", "2027-01-01T14:00"], "temperature_2m": [4.1, 3.8], "precipitation": [0.0, 0.2]},
    }
    items = normalize_weather(payload, source_url="https://api.open-meteo.com/v1/forecast")
    assert len(items) == 3
    assert items[0].category == "weather_current"
    assert items[1].category == "weather_forecast"
    assert items[2].properties["precipitation"] == 0.2


def test_weather_fetch_validates_coordinates_and_builds_keyless_request():
    captured = {}

    def get(url, **kwargs):
        captured.update(url=url, kwargs=kwargs)
        return _Response({"latitude": 1, "longitude": 2, "current": {}, "hourly": {"time": []}}, url=url)

    result = fetch_weather(latitude=1, longitude=2, forecast_days=1, request_get=get)
    assert result.credentials_required == ()
    assert captured["kwargs"]["params"]["latitude"] == 1
    assert captured["kwargs"]["params"]["forecast_days"] == 1
    with pytest.raises(ValueError, match="WGS84"):
        fetch_weather(latitude=91, longitude=2, request_get=get)
