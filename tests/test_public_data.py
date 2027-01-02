import pytest

from app.services.public_data import PublicDataConfigurationError, fetch_json_records, fetch_reliefweb, fetch_weather


class Response:
    def __init__(self, payload):
        self.payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self.payload


def test_json_connector_accepts_common_api_envelopes() -> None:
    for payload in (
        {"results": [{"title": "Result", "url": "https://example.test/result"}]},
        {"features": [{"name": "Feature", "landingPage": "https://example.test/feature"}]},
        {"hits": {"hits": [{"_source": {"name": "Hit"}}]}},
        [{"label": "Root record"}],
    ):
        result = fetch_json_records(
            "https://example.test/api",
            request_get=lambda *args, _payload=payload, **kwargs: Response(_payload),
        )
        assert len(result.items) == 1
def test_reliefweb_requires_explicit_appname_and_uses_it() -> None:
    class ReliefResponse(Response):
        pass

    payload = {"data": [{"id": 7, "fields": {"title": "Situation update", "url_alias": "https://reliefweb.int/report/test", "body": "Update"}}]}
    calls = []

    def request_get(url, **kwargs):
        calls.append(kwargs.get("params"))
        return ReliefResponse(payload)

    result = fetch_reliefweb(appname="synoptic-test", request_get=request_get)
    assert len(result.items) == 1
    assert calls == [{"appname": "synoptic-test", "limit": 100}]


def test_reliefweb_without_appname_fails_before_network() -> None:
    with pytest.raises(PublicDataConfigurationError, match="appname"):
        fetch_reliefweb(appname=None, request_get=lambda *args, **kwargs: pytest.fail("network must not be called"))


def test_weather_normalization_is_deterministic() -> None:
    payload = {
        "latitude": 50.0,
        "longitude": 3.0,
        "current": {"time": "2027-01-02T00:00", "temperature_2m": 4.0},
        "hourly": {"time": ["2027-01-02T00:00"], "temperature_2m": [4.0]},
    }
    result = fetch_weather(
        latitude=50.0,
        longitude=3.0,
        request_get=lambda *args, **kwargs: Response(payload),
    )
    assert result.connector == "weather"
    assert len(result.items) == 2
    assert result.items[0].latitude == 50.0
