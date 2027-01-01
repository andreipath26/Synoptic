import hashlib
from dataclasses import dataclass

import feedparser
import httpx


@dataclass
class FeedItem:
    title: str
    url: str
    summary: str
    published_at: str | None
    content_hash: str


@dataclass
class FeedResponse:
    items: list[FeedItem]
    etag: str | None
    last_modified: str | None
    not_modified: bool = False


def _hash_item(url: str, title: str, summary: str) -> str:
    value = "|".join((url.strip(), title.strip(), summary.strip()))
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def fetch_feed(
    url: str,
    timeout: float = 20.0,
    etag: str | None = None,
    last_modified: str | None = None,
) -> FeedResponse:
    request_headers = {"User-Agent": "Synoptic/0.1 (+https://github.com/andreipath26/Synoptic)"}
    if etag:
        request_headers["If-None-Match"] = etag
    if last_modified:
        request_headers["If-Modified-Since"] = last_modified
    response = httpx.get(
        url,
        timeout=timeout,
        follow_redirects=True,
        headers=request_headers,
    )
    if (
        response.status_code in {502, 503, 504}
        and url.startswith("https://api.gdeltproject.org/")
    ):
        # Some constrained networks reset the HTTPS route to GDELT while its
        # public RSS endpoint remains reachable over HTTP. Keep this fallback
        # specific to GDELT; all other sources retain normal HTTPS behavior.
        response = httpx.get(
            "http://" + url.removeprefix("https://"),
            timeout=timeout,
            follow_redirects=True,
            headers=request_headers,
        )
    if response.status_code == 304:
        return FeedResponse([], response.headers.get("etag", etag), response.headers.get("last-modified", last_modified), True)
    response.raise_for_status()
    parsed = feedparser.parse(response.content)
    if getattr(parsed, "bozo", False) and not parsed.entries:
        raise ValueError("The source did not contain a readable RSS or Atom feed.")

    items: list[FeedItem] = []
    for entry in parsed.entries:
        title = str(entry.get("title", "")).strip()
        link = str(entry.get("link", "")).strip()
        summary = str(entry.get("summary", entry.get("description", ""))).strip()
        if not title or not link:
            continue
        published = entry.get("published") or entry.get("updated")
        items.append(
            FeedItem(
                title=title,
                url=link,
                summary=summary,
                published_at=str(published) if published else None,
                content_hash=_hash_item(link, title, summary),
            )
        )
    return FeedResponse(
        items,
        response.headers.get("etag"),
        response.headers.get("last-modified"),
    )
