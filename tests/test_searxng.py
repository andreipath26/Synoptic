import json

import pytest

from app.services.searxng import (
    SearXNGConfigurationError,
    normalize_json,
    normalize_rss,
    search,
)


class _Response:
    def __init__(self, payload=None, *, content=b"", text="", url="https://search.example/search"):
        self._payload = payload
        self.content = content
        self.text = text or (content.decode("utf-8") if isinstance(content, bytes) else str(content))
        self.url = url

    def raise_for_status(self):
        return None

    def json(self):
        return self._payload


def test_no_public_instance_or_implicit_default_is_used():
    with pytest.raises(SearXNGConfigurationError, match="explicitly configured"):
        search("climate")

    with pytest.raises(SearXNGConfigurationError, match=r"absolute HTTP\(S\) URL"):
        search("climate", base_url="searx.be")


def test_json_search_uses_configured_instance_and_normalizes_provenance():
    calls = []
    payload = {
        "query": "earthquake",
        "results": [
            {
                "title": "Earthquake update",
                "url": "https://example.org/earthquake",
                "content": "Observed shaking near the coast.",
                "publishedDate": "2027-01-01T12:00:00+00:00",
                "engines": ["brave", "google"],
                "category": "news",
                "thumbnail": "https://example.org/image.jpg",
            },
            {"title": "Missing link is ignored"},
        ],
    }

    def get(url, **kwargs):
        calls.append((url, kwargs))
        return _Response(payload, text=json.dumps(payload), url=url)

    result = search(
        "earthquake",
        base_url="https://search.internal/",
        language="en",
        categories=["news", "general"],
        page=2,
        request_get=get,
    )

    assert len(result.items) == 1
    assert result.endpoint == "https://search.internal/search"
    assert result.format == "json"
    assert result.page == 2
    assert result.categories == ("general", "news")
    assert result.items[0].engines == ("brave", "google")
    assert result.items[0].category == "news"
    assert result.items[0].metadata["thumbnail"].endswith("image.jpg")
    assert result.items[0].content_hash
    assert calls[0][0] == "https://search.internal/search"
    assert calls[0][1]["params"] == {
        "q": "earthquake",
        "format": "json",
        "pageno": 2,
        "language": "en",
        "categories": "general,news",
    }


def test_rss_search_normalizes_feed_items():
    rss = b"""<?xml version='1.0'?>
    <rss version='2.0'><channel><title>Search</title>
      <item><title>Flood report</title><link>https://example.org/flood</link>
      <description>Local authorities issued an update.</description>
      <pubDate>Wed, 01 Jan 2027 12:00:00 GMT</pubDate></item>
    </channel></rss>"""

    result = search(
        "flood",
        base_url="http://127.0.0.1:8080",
        response_format="rss",
        request_get=lambda url, **kwargs: _Response(content=rss, url=url),
    )

    assert len(result.items) == 1
    assert result.items[0].title == "Flood report"
    assert result.items[0].url == "https://example.org/flood"
    assert "Local authorities" in result.items[0].summary
    assert result.items[0].result_type == "rss"


def test_normalizers_are_safe_for_empty_or_malformed_records():
    assert normalize_json({"results": []}) == []
    assert normalize_json({"results": [{"title": "No URL"}, "not-a-record"]}) == []
    assert normalize_rss(b"<rss><channel><item><title>No link</title></item></channel></rss>") == []

    with pytest.raises(ValueError, match="non-list"):
        normalize_json({"results": {"title": "wrong shape"}})


def test_search_validates_query_page_and_format_before_network():
    get = lambda *_args, **_kwargs: pytest.fail("network should not be called")
    with pytest.raises(ValueError, match="must not be empty"):
        search("  ", base_url="https://search.example", request_get=get)
    with pytest.raises(ValueError, match="at least 1"):
        search("test", base_url="https://search.example", page=0, request_get=get)
    with pytest.raises(ValueError, match="json.*rss"):
        search("test", base_url="https://search.example", response_format="html", request_get=get)

