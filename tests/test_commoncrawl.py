import json

from app.services.commoncrawl import lookup


class Response:
    text = json.dumps({
        "url": "https://example.org/page",
        "timestamp": "20270101120000",
        "status": "200",
        "mime": "text/html",
        "digest": "sha256:test",
        "length": "123",
        "offset": "456",
        "filename": "crawl.warc.gz",
    })

    def raise_for_status(self):
        return None


def test_commoncrawl_lookup_is_explicit_and_on_demand():
    calls = []

    def get(url, **kwargs):
        calls.append((url, kwargs))
        return Response()

    captures = lookup("example.org/*", index_url="https://index.example/CC-index", request_get=get)
    assert captures[0].url == "https://example.org/page"
    assert captures[0].length == 123
    assert calls[0][1]["params"]["output"] == "json"
