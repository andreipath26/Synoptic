"""Optional self-hosted SearXNG search connector.

SearXNG is deliberately an opt-in connector.  Synoptic never selects a public
instance, guesses an instance, or falls back to a hosted search service.  A
user or administrator must configure the base URL of an instance they control
or are authorised to use.

The normalised items subclass the existing ``FeedItem`` shape so the result
can be handed to the existing ingestion pipeline later without making
SearXNG a mandatory dependency or changing other files.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Callable, Iterable, Mapping
from urllib.parse import urlparse

import feedparser
import httpx

from app.services.rss import FeedItem, _hash_item


class SearXNGConfigurationError(ValueError):
    """Raised when no valid, explicitly configured SearXNG instance exists."""


@dataclass
class SearXNGItem(FeedItem):
    """A normalised result with SearXNG-specific provenance metadata."""

    engines: tuple[str, ...] = ()
    category: str | None = None
    result_type: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class SearXNGResult:
    """Search response preserving normalised items and the original payload."""

    query: str
    endpoint: str
    format: str
    items: list[SearXNGItem]
    raw_payload: str = ""
    page: int = 1
    language: str | None = None
    categories: tuple[str, ...] = ()


def _configured_base_url(base_url: str | None) -> str:
    if not base_url or not base_url.strip():
        raise SearXNGConfigurationError(
            "SearXNG is optional and requires an explicitly configured self-hosted base URL"
        )
    value = base_url.strip().rstrip("/")
    parsed = urlparse(value)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise SearXNGConfigurationError("SearXNG base URL must be an absolute HTTP(S) URL")
    if parsed.query or parsed.fragment:
        raise SearXNGConfigurationError("SearXNG base URL must not contain a query or fragment")
    return value


def _request(
    endpoint: str,
    *,
    params: Mapping[str, Any],
    request_get: Callable | None = None,
    timeout: float = 30.0,
):
    request_get = request_get or httpx.get
    response = request_get(
        endpoint,
        params=dict(params),
        timeout=timeout,
        follow_redirects=True,
        headers={"User-Agent": "Synoptic/0.1 (+https://github.com/andreipath26/Synoptic)"},
    )
    response.raise_for_status()
    return response


def _text(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def _engines(value: Any) -> tuple[str, ...]:
    if isinstance(value, str):
        values: Iterable[Any] = value.split(",")
    elif isinstance(value, (list, tuple, set)):
        values = value
    else:
        values = ()
    return tuple(sorted({_text(engine) for engine in values if _text(engine)}))


def _json_item(record: Mapping[str, Any], index: int) -> SearXNGItem | None:
    url = _text(record.get("url") or record.get("link"))
    if not url:
        return None
    title = _text(record.get("title")) or url
    summary = _text(record.get("content") or record.get("snippet") or record.get("description"))
    published = _text(
        record.get("publishedDate")
        or record.get("published_date")
        or record.get("published")
        or record.get("date")
    ) or None
    engines = _engines(record.get("engines") or record.get("engine"))
    category = _text(record.get("category")) or None
    result_type = _text(record.get("type") or record.get("template")) or None
    metadata = {
        key: value
        for key, value in record.items()
        if key not in {"title", "url", "link", "content", "snippet", "description", "publishedDate", "published_date", "published", "date", "engines", "engine", "category", "type", "template"}
    }
    return SearXNGItem(
        title=title[:500],
        url=url,
        summary=summary[:10_000],
        published_at=published,
        content_hash=_hash_item(url, title, summary),
        engines=engines,
        category=category,
        result_type=result_type,
        metadata=metadata,
    )


def normalize_json(payload: Mapping[str, Any]) -> list[SearXNGItem]:
    """Normalise a SearXNG JSON response while retaining per-result metadata."""

    records = payload.get("results", [])
    if not isinstance(records, list):
        raise ValueError("SearXNG JSON response has a non-list 'results' field")
    return [
        item
        for index, record in enumerate(records)
        if isinstance(record, Mapping)
        for item in [_json_item(record, index)]
        if item is not None
    ]


def _rss_item(entry: Mapping[str, Any]) -> SearXNGItem | None:
    url = _text(entry.get("link"))
    if not url:
        return None
    title = _text(entry.get("title")) or url
    summary = _text(entry.get("summary") or entry.get("description") or entry.get("content"))
    published = _text(entry.get("published") or entry.get("updated")) or None
    return SearXNGItem(
        title=title[:500],
        url=url,
        summary=summary[:10_000],
        published_at=published,
        content_hash=_hash_item(url, title, summary),
        engines=_engines(entry.get("engine") or entry.get("engines")),
        category=_text(entry.get("category")) or None,
        result_type="rss",
        metadata={},
    )


def normalize_rss(payload: bytes | str) -> list[SearXNGItem]:
    """Normalise a SearXNG RSS response using the existing feed parser."""

    parsed = feedparser.parse(payload)
    return [
        item
        for entry in parsed.entries
        for item in [_rss_item(entry)]
        if item is not None
    ]


def search(
    query: str,
    *,
    base_url: str | None = None,
    language: str | None = None,
    categories: Iterable[str] = (),
    page: int = 1,
    response_format: str = "json",
    timeout: float = 30.0,
    request_get: Callable | None = None,
) -> SearXNGResult:
    """Search an explicitly configured SearXNG instance.

    ``response_format`` is limited to SearXNG's JSON and RSS output formats.
    No public instance or default base URL is ever used.
    """

    query = query.strip()
    if not query:
        raise ValueError("SearXNG search query must not be empty")
    if page < 1:
        raise ValueError("SearXNG page must be at least 1")
    response_format = response_format.casefold().strip()
    if response_format not in {"json", "rss"}:
        raise ValueError("SearXNG response_format must be 'json' or 'rss'")
    configured_url = _configured_base_url(base_url)
    endpoint = f"{configured_url}/search"
    category_values = tuple(sorted({value.strip() for value in categories if value and value.strip()}))
    params: dict[str, Any] = {
        "q": query,
        "format": response_format,
        "pageno": page,
    }
    if language and language.strip():
        params["language"] = language.strip()
    if category_values:
        params["categories"] = ",".join(category_values)
    response = _request(endpoint, params=params, request_get=request_get, timeout=timeout)
    raw_payload = response.text
    if response_format == "json":
        try:
            payload = response.json()
        except (TypeError, ValueError) as exc:
            raise ValueError("SearXNG JSON response could not be decoded") from exc
        if not isinstance(payload, Mapping):
            raise ValueError("SearXNG JSON response must be an object")
        items = normalize_json(payload)
        raw_payload = json.dumps(payload, ensure_ascii=False)
    else:
        items = normalize_rss(response.content if hasattr(response, "content") else response.text)
    return SearXNGResult(
        query=query,
        endpoint=endpoint,
        format=response_format,
        items=items,
        raw_payload=raw_payload,
        page=page,
        language=language.strip() if language and language.strip() else None,
        categories=category_values,
    )


def search_searxng(query: str, **kwargs: Any) -> SearXNGResult:
    """Named facade for callers that prefer connector-specific function names."""

    return search(query, **kwargs)

