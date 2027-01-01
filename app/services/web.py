import re
from html.parser import HTMLParser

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
        text = re.sub(r"\\s+", " ", data).strip()
        if not text:
            return
        if self.in_title:
            self.title_parts.append(text)
        self.text_parts.append(text)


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
