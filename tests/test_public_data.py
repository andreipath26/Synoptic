from app.services.public_data import fetch_json_records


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


