"""Metadata-only media inspection for video and audio sources.

This module deliberately never downloads or redistributes media.  For remote
URLs it uses a HEAD request and, when explicitly enabled, fetches only the
surrounding HTML page to discover public metadata and caption/transcript links.
Local inspection uses filesystem metadata and optional, best-effort metadata
readers when they are installed.
"""

from __future__ import annotations

import hashlib
import html
import importlib
import json
import mimetypes
import os
import re
import subprocess
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Mapping
from urllib.parse import unquote, urljoin, urlparse

import httpx

from app.services.rss import FeedItem, _hash_item


USER_AGENT = "Synoptic/0.1 (+https://github.com/andreipath26/Synoptic)"
_MEDIA_EXTENSIONS = {
    ".mp4": "video/mp4", ".m4v": "video/mp4", ".webm": "video/webm",
    ".mov": "video/quicktime", ".mkv": "video/x-matroska", ".avi": "video/x-msvideo",
    ".mp3": "audio/mpeg", ".m4a": "audio/mp4", ".aac": "audio/aac",
    ".wav": "audio/wav", ".flac": "audio/flac", ".ogg": "audio/ogg",
    ".oga": "audio/ogg", ".opus": "audio/opus",
}
MEDIA_SUFFIXES = frozenset(_MEDIA_EXTENSIONS)


def _clean(value: Any) -> str:
    return re.sub(r"\s+", " ", html.unescape(str(value or ""))).strip()


def _number(value: Any) -> float | None:
    if value is None or value == "":
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if number >= 0 else None


def _duration(value: Any) -> float | None:
    if isinstance(value, (int, float)):
        return _number(value)
    text = _clean(value)
    if not text:
        return None
    if re.fullmatch(r"\d+(?::\d+){1,2}(?:\.\d+)?", text):
        parts = [float(part) for part in text.split(":")]
        total = parts[-1]
        if len(parts) == 2:
            total += parts[0] * 60
        else:
            total += parts[1] * 60 + parts[0] * 3600
        return total
    match = re.fullmatch(r"PT(?:(\d+(?:\.\d+)?)H)?(?:(\d+(?:\.\d+)?)M)?(?:(\d+(?:\.\d+)?)S)?", text, re.I)
    if match:
        hours, minutes, seconds = (_number(part) or 0 for part in match.groups())
        return hours * 3600 + minutes * 60 + seconds
    return _number(text)


def _content_type(value: str | None, name: str) -> str:
    value = _clean(value).split(";", 1)[0].lower()
    if value and value != "application/octet-stream":
        return value
    return _MEDIA_EXTENSIONS.get(Path(urlparse(name).path).suffix.lower(), mimetypes.guess_type(name)[0] or value or "application/octet-stream")


def _title_fallback(source: str) -> str:
    parsed = urlparse(source)
    candidate = unquote(Path(parsed.path).name) if parsed.path else ""
    candidate = re.sub(r"\.(?:[a-z0-9]{2,5})$", "", candidate, flags=re.I)
    candidate = re.sub(r"[-_]+", " ", candidate).strip()
    return candidate or (parsed.netloc or Path(source).stem or "Media source")


def _hash(*values: str) -> str:
    return hashlib.sha256("|".join(values).encode("utf-8")).hexdigest()


@dataclass
class MediaMetadata:
    url: str
    title: str
    content_type: str
    media_type: str
    duration_seconds: float | None = None
    captions_url: str | None = None
    transcript_url: str | None = None
    metadata: dict[str, Any] = field(default_factory=dict)
    local_path: str | None = None
    size_bytes: int | None = None
    modified_at: str | None = None
    source_kind: str = "remote"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class MediaObservation:
    title: str
    url: str
    summary: str
    published_at: str | None
    content_hash: str
    observation_type: str = "media"
    timestamp_start: float | None = None
    timestamp_end: float | None = None
    media: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _html_metadata(page: str, page_url: str) -> dict[str, Any]:
    """Extract common OpenGraph, JSON-LD, and track metadata without a parser dependency."""
    result: dict[str, Any] = {}
    for match in re.finditer(r'<meta\s+[^>]*(?:property|name)=["\']([^"\']+)["\'][^>]*content=["\']([^"\']*)["\'][^>]*>', page, re.I):
        key, value = match.groups()
        key = key.casefold()
        mapped = {
            "og:title": "title",
            "twitter:title": "title",
            "og:video": "content_url",
            "og:video:url": "content_url",
            "og:video:secure_url": "content_url",
            "og:video:type": "content_type",
            "og:video:duration": "duration",
            "video:duration": "duration",
            "og:description": "description",
        }.get(key, key)
        result[mapped] = _clean(value)
    for match in re.finditer(r'<(?:track|link)\s+[^>]*?(?:src|href)=["\']([^"\']+)["\'][^>]*>', page, re.I):
        href = urljoin(page_url, html.unescape(match.group(1)))
        tag = match.group(0).casefold()
        if "caption" in tag or "subtitle" in tag or "subtitles" in tag:
            result.setdefault("captions_url", href)
    for match in re.finditer(r'<script\s+[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', page, re.I | re.S):
        try:
            payload = json.loads(html.unescape(match.group(1)))
        except (TypeError, ValueError):
            continue
        records = payload if isinstance(payload, list) else [payload]
        for record in records:
            if not isinstance(record, Mapping):
                continue
            for key, target in (("name", "title"), ("headline", "title"), ("duration", "duration"), ("contentUrl", "content_url"), ("transcript", "transcript_url"), ("encodingFormat", "content_type")):
                if record.get(key) and target not in result:
                    result[target] = record[key]
            if record.get("caption") and "captions_url" not in result:
                result["captions_url"] = record["caption"]
    for key in ("content_url", "captions_url", "transcript_url"):
        if result.get(key):
            result[key] = urljoin(page_url, str(result[key]))
    return result


def _optional_local_metadata(path: Path) -> dict[str, Any]:
    """Try optional readers without making them installation requirements."""
    metadata: dict[str, Any] = {}
    try:
        mutagen = importlib.import_module("mutagen")
        audio = mutagen.File(str(path), easy=True)
        if audio is not None:
            if getattr(audio, "info", None) and getattr(audio.info, "length", None) is not None:
                metadata["duration_seconds"] = float(audio.info.length)
            for key in ("title", "album", "artist", "date"):
                value = audio.get(key)
                if value:
                    metadata[key] = value[0] if isinstance(value, list) else value
    except (ImportError, OSError, TypeError, ValueError):
        pass
    return metadata


def _ffprobe_metadata(path: Path) -> dict[str, Any]:
    """Use ffprobe only if already installed; never invokes a downloader."""
    try:
        result = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", str(path)], capture_output=True, text=True, timeout=5, check=False)
        if result.returncode != 0 or not result.stdout:
            return {}
        payload = json.loads(result.stdout)
        info = payload.get("format", {}) if isinstance(payload, dict) else {}
        return {"duration_seconds": _duration(info.get("duration")), "format": info.get("format_name"), "tags": info.get("tags", {})}
    except (FileNotFoundError, OSError, subprocess.SubprocessError, ValueError):
        return {}


def inspect_media(source: str | os.PathLike[str], *, timeout: float = 15.0, fetch_page: bool = True, client: Any = None) -> MediaMetadata:
    """Inspect a public media URL or local file without downloading media bytes."""
    source_text = os.fspath(source)
    parsed = urlparse(source_text)
    is_remote = parsed.scheme in {"http", "https"}
    if not is_remote:
        path = Path(source_text).expanduser()
        stat = path.stat()
        content_type = _content_type(None, str(path))
        metadata = _optional_local_metadata(path)
        metadata.update({key: value for key, value in _ffprobe_metadata(path).items() if value is not None})
        return MediaMetadata(str(path), _title_fallback(str(path)), content_type, content_type.split("/", 1)[0], metadata.get("duration_seconds"), metadata=metadata, local_path=str(path), size_bytes=stat.st_size, modified_at=datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat(), source_kind="local")

    headers: dict[str, str] = {}
    response_url = source_text
    requester = client or httpx
    response = requester.head(source_text, timeout=timeout, follow_redirects=True, headers={"User-Agent": USER_AGENT})
    if getattr(response, "status_code", 200) >= 400:
        response.raise_for_status()
    headers = {str(key).lower(): str(value) for key, value in getattr(response, "headers", {}).items()}
    response_url = str(getattr(response, "url", source_text))
    metadata: dict[str, Any] = {}
    if fetch_page and not headers.get("content-type", "").startswith(("audio/", "video/")):
        page = requester.get(source_text, timeout=timeout, follow_redirects=True, headers={"User-Agent": USER_AGENT})
        if getattr(page, "status_code", 200) < 400:
            metadata = _html_metadata(getattr(page, "text", ""), str(getattr(page, "url", source_text)))
            response_url = str(getattr(page, "url", response_url))
    content_type = _content_type(metadata.get("content_type") or headers.get("content-type"), metadata.get("content_url") or response_url)
    duration = _duration(headers.get("x-duration") or headers.get("x-content-duration") or metadata.get("duration"))
    title = _clean(metadata.get("title") or headers.get("x-title")) or _title_fallback(response_url)
    media_url = _clean(metadata.get("content_url")) or response_url
    return MediaMetadata(media_url, title, content_type, content_type.split("/", 1)[0], duration, metadata.get("captions_url"), metadata.get("transcript_url"), metadata, source_kind="remote")


def media_observation(media: MediaMetadata, *, timestamp_start: float | None = None, timestamp_end: float | None = None, title: str | None = None, summary: str | None = None, published_at: str | None = None) -> MediaObservation:
    """Create a normalized observation that can later be anchored to a timestamp."""
    start = _number(timestamp_start)
    end = _number(timestamp_end)
    if start is not None and end is not None and end < start:
        raise ValueError("timestamp_end must be greater than or equal to timestamp_start")
    display_title = _clean(title) or media.title
    display_summary = _clean(summary) or f"{media.media_type.title()} source: {media.title}"
    if start is not None:
        display_summary += f" [{start:g}s" + (f"–{end:g}s]" if end is not None else "+]")
    return MediaObservation(display_title, media.url, display_summary, published_at, _hash(media.url, display_title, display_summary), timestamp_start=start, timestamp_end=end, media=media.to_dict())


def timestamp_observations(media: MediaMetadata, timestamps: Iterable[tuple[float, float | None]]) -> list[MediaObservation]:
    return [media_observation(media, timestamp_start=start, timestamp_end=end) for start, end in timestamps]


def _caption_seconds(value: str) -> float | None:
    match = re.search(r"(\d{1,2}):([0-5]\d):([0-5]\d)(?:[,.](\d{1,3}))?", value)
    if not match:
        return None
    hours, minutes, seconds, millis = match.groups()
    return int(hours) * 3600 + int(minutes) * 60 + int(seconds) + (int((millis or "0").ljust(3, "0")) / 1000)


def parse_captions(payload: str, source_url: str, *, media: MediaMetadata | None = None) -> list[FeedItem]:
    """Normalize WebVTT/SRT/plain transcript text into timestamped items."""
    lines = payload.replace("\r", "").split("\n")
    items: list[FeedItem] = []
    start: float | None = None
    end: float | None = None
    text_lines: list[str] = []
    def flush() -> None:
        nonlocal start, end, text_lines
        text = _clean(" ".join(text_lines))
        if text:
            suffix = f"#t={start:g}" if start is not None else f"#cue={len(items) + 1}"
            url = f"{media.url if media else source_url}{suffix}"
            summary = text + (f" [{start:g}s" + (f"–{end:g}s]" if end is not None else "+]") if start is not None else "")
            items.append(FeedItem(f"Transcript segment {len(items) + 1}", url, summary, None, _hash_item(url, text, summary)))
        start, end, text_lines = None, None, []
    for line in lines:
        timing = re.search(r"(\d{1,2}:\d{2}:\d{2}[,.]\d{1,3})\s*-->\s*(\d{1,2}:\d{2}:\d{2}[,.]\d{1,3})", line)
        if timing:
            flush()
            start, end = _caption_seconds(timing.group(1)), _caption_seconds(timing.group(2))
            continue
        if not line.strip() or line.strip().upper() in {"WEBVTT", "NOTE"} or line.strip().isdigit():
            if text_lines and not line.strip():
                flush()
            continue
        text_lines.append(re.sub(r"<[^>]+>", "", line))
    flush()
    if not items and _clean(payload):
        text = _clean(payload)
        items.append(FeedItem(media.title if media else "Transcript", source_url, text, None, _hash_item(source_url, text, text)))
    return items


def fetch_media(url: str, *, timeout: float = 20.0) -> tuple[list[FeedItem], str]:
    """Inspect a media page and ingest openly linked captions/transcripts."""
    media = inspect_media(url, timeout=timeout)
    items = [FeedItem(media.title, media.url, f"{media.media_type.title()} source: {media.title}", None, _hash_item(media.url, media.title, media.title))]
    transcript_url = media.transcript_url or media.captions_url
    raw = ""
    if transcript_url:
        response = httpx.get(transcript_url, timeout=timeout, follow_redirects=True, headers={"User-Agent": USER_AGENT})
        response.raise_for_status()
        raw = response.text
        items.extend(parse_captions(raw, transcript_url, media=media))
    return items, json.dumps({"media": media.to_dict(), "transcript_url": transcript_url, "transcript_items": len(items) - 1}, ensure_ascii=False)


extract_media_metadata = inspect_media

