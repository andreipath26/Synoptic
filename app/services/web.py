import re
from html.parser import HTMLParser
from urllib.parse import urljoin

import httpx

from app.services.rss import FeedItem, _hash_item


class _TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.in_title = False
        self.in_script = False
        self.title_parts: list[str] = []
        self.text_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        self.in_title = tag.lower() == "title"
        self.in_script = tag.lower() in {"script", "style", "noscript"}

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self.in_title = False
        if tag.lower() in {"script", "style", "noscript"}:
            self.in_script = False

    def handle_data(self, data: str) -> None:
        if self.in_script:
            return
        text = re.sub(r"\s+", " ", data).strip()
        if not text:
            return
        if self.in_title:
            self.title_parts.append(text)
        self.text_parts.append(text)


class _FeedLinkExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[dict[str, str]] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag.lower() != "link":
            return
        values = {key.lower(): value for key, value in attrs if value}
        rel = values.get("rel", "").lower().split()
        content_type = values.get("type", "").lower()
        if "alternate" in rel and ("rss" in content_type or "atom" in content_type or "feed" in content_type):
            self.links.append({"url": values.get("href", ""), "type": content_type})


def discover_feeds(url: str, timeout: float = 20.0) -> list[dict[str, str]]:
    response = httpx.get(
        url,
        timeout=timeout,
        follow_redirects=True,
        headers={"User-Agent": "Synoptic/0.1 (+https://github.com/andreipath26/Synoptic)"},
    )
    response.raise_for_status()
    parser = _FeedLinkExtractor()
    parser.feed(response.text)
    discovered: list[dict[str, str]] = []
    seen: set[str] = set()
    for link in parser.links:
        absolute = urljoin(str(response.url), link["url"])
        if absolute not in seen:
            discovered.append({"url": absolute, "type": link["type"] or "application/rss+xml"})
            seen.add(absolute)
    return discovered


def fetch_webpage(url: str, timeout: float = 20.0) -> FeedItem:
    response = httpx.get(
        url,
        timeout=timeout,
        follow_redirects=True,
        headers={"User-Agent": "Synoptic/0.1 (+https://github.com/andreipath26/Synoptic)"},
    )
    response.raise_for_status()
    parser = _TextExtractor()
    parser.feed(response.text)
    title = " ".join(parser.title_parts).strip() or url
    summary = " ".join(parser.text_parts[:300]).strip()
    return FeedItem(
        title=title[:500],
        url=str(response.url),
        summary=summary[:10_000],
        published_at=None,
        content_hash=_hash_item(str(response.url), title, summary),
    )
