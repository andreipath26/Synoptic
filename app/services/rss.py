import csv
import hashlib
import io
import zipfile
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


def fetch_gdelt_events(timeout: float = 30.0, limit: int = 200) -> list[FeedItem]:
    """Fetch the latest official GDELT event export without the rate-limited DOC API."""
    update_response = httpx.get(
        "https://data.gdeltproject.org/gdeltv2/lastupdate.txt",
        timeout=timeout,
        follow_redirects=True,
        headers={"User-Agent": "Synoptic/0.1 (+https://github.com/andreipath26/Synoptic)"},
    )
    update_response.raise_for_status()
    export_url = next(
        (line.split()[-1] for line in update_response.text.splitlines() if ".export.CSV.zip" in line),
        None,
    )
    if not export_url:
        raise ValueError("GDELT did not publish a current event export URL.")
    archive_response = httpx.get(export_url, timeout=timeout, follow_redirects=True)
    archive_response.raise_for_status()
    items: list[FeedItem] = []
    with zipfile.ZipFile(io.BytesIO(archive_response.content)) as archive:
        member = archive.namelist()[0]
        reader = csv.reader(io.TextIOWrapper(archive.open(member), encoding="utf-8", errors="replace"), delimiter="\t")
        for row in reader:
            if len(row) <= 60:
                continue
            actor_one = row[6].strip() or row[5].strip() or "Unknown actor"
            actor_two = row[16].strip() or row[15].strip()
            event_code = row[26].strip() or "event"
            place = row[52].strip() or row[53].strip()
            title = f"GDELT event {event_code}: {actor_one}"
            if actor_two:
                title += f" and {actor_two}"
            summary = f"Global event record{f' near {place}' if place else ''}. " \
                f"Mentions: {row[31] or '0'}; sources: {row[32] or '0'}; tone: {row[34] or 'unknown'}."
            source_url = row[60].strip() or export_url
            items.append(FeedItem(
                title=title[:500],
                url=source_url,
                summary=summary[:10_000],
                published_at=row[59].strip() or None,
                content_hash=_hash_item(source_url, title, summary),
            ))
            if len(items) >= limit:
                break
    return items
