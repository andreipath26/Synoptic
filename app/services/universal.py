"""Lightweight universal HTTP source normalisation.

This connector intentionally keeps the dependency footprint small. It handles
common public text formats directly and emits the same FeedItem contract used
by RSS, JSON, and specialised connectors.
"""

from __future__ import annotations

import csv
import io
import json
import re
import xml.etree.ElementTree as ET
from typing import Any
from urllib.parse import urljoin

import feedparser
import httpx

from app.services.rss import FeedItem, _hash_item


USER_AGENT = "Synoptic/0.1 (+https://github.com/andreipath26/Synoptic)"


def _text(value: Any) -> str:
    return re.sub(r"\s+", " ", str(value or "")).strip()


def _item(title: str, url: str, summary: str, published: Any = None) -> FeedItem:
    title = _text(title) or url
    url = _text(url)
    summary = _text(summary)
    return FeedItem(title[:500], url, summary[:10_000], _text(published) or None, _hash_item(url, title, summary))


def _json_items(payload: Any, source_url: str) -> list[FeedItem]:
    records = payload if isinstance(payload, list) else None
    if records is None and isinstance(payload, dict):
        for key in ("data", "results", "items", "records", "features", "entries"):
            if isinstance(payload.get(key), list):
                records = payload[key]
                break
        if records is None and isinstance(payload.get("hits"), dict):
            records = payload["hits"].get("hits")
    if not isinstance(records, list):
        records = [payload] if isinstance(payload, dict) else []
    result: list[FeedItem] = []
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            continue
        record = record.get("_source", record) if isinstance(record.get("_source"), dict) else record
        url = str(record.get("url") or record.get("link") or record.get("landingPage") or f"{source_url}#record-{index + 1}")
        result.append(_item(
            record.get("title") or record.get("name") or record.get("label") or record.get("id") or f"Record {index + 1}",
            url,
            record.get("summary") or record.get("description") or record.get("notes") or json.dumps(record, ensure_ascii=False),
            record.get("published_at") or record.get("published") or record.get("date") or record.get("updated"),
        ))
    return result


def _csv_items(content: str, source_url: str) -> list[FeedItem]:
    reader = csv.DictReader(io.StringIO(content))
    result: list[FeedItem] = []
    for index, record in enumerate(reader):
        clean = {str(key): value for key, value in record.items() if key}
        result.append(_item(
            clean.get("title") or clean.get("name") or clean.get("event") or f"CSV record {index + 1}",
            clean.get("url") or clean.get("link") or f"{source_url}#row-{index + 2}",
            clean.get("summary") or clean.get("description") or json.dumps(clean, ensure_ascii=False),
            clean.get("published") or clean.get("date") or clean.get("timestamp"),
        ))
    return result


def _xml_items(content: str, source_url: str, *, cap: bool = False) -> list[FeedItem]:
    root = ET.fromstring(content)
    if cap:
        infos = [node for node in root.iter() if node.tag.rsplit("}", 1)[-1] == "info"]
        result = []
        for index, info in enumerate(infos):
            values = {node.tag.rsplit("}", 1)[-1]: _text(node.text) for node in info.iter() if node.text}
            result.append(_item(values.get("event") or "Public alert", f"{source_url}#alert-{index + 1}", values.get("description") or json.dumps(values, ensure_ascii=False), values.get("sent") or values.get("effective")))
        return result
    result = []
    for index, node in enumerate(list(root)):
        values = {child.tag.rsplit("}", 1)[-1].lower(): _text(child.text) for child in node.iter() if child.text}
        title = values.get("title") or values.get("name") or values.get("event") or f"XML record {index + 1}"
        link = values.get("link") or values.get("url") or values.get("loc") or f"{source_url}#record-{index + 1}"
        result.append(_item(title, urljoin(source_url, link), values.get("description") or values.get("summary") or json.dumps(values, ensure_ascii=False), values.get("published") or values.get("updated") or values.get("date")))
    return result


def fetch_universal(url: str, kind: str = "auto", timeout: float = 30.0) -> tuple[list[FeedItem], str]:
    response = httpx.get(url, timeout=timeout, follow_redirects=True, headers={"User-Agent": USER_AGENT})
    response.raise_for_status()
    content = response.content
    text = response.text
    content_type = response.headers.get("content-type", "").casefold()
    effective_kind = kind.casefold()
    if effective_kind in {"auto", "xml", "cap", "rss", "atom"} and ("xml" in content_type or text.lstrip().startswith("<")):
        if effective_kind == "cap" or "alert" in text[:500].casefold():
            items = _xml_items(text, str(response.url), cap=True)
        else:
            parsed = feedparser.parse(content)
            items = [_item(entry.get("title"), entry.get("link"), entry.get("summary") or entry.get("description"), entry.get("published") or entry.get("updated")) for entry in parsed.entries if entry.get("link")]
            items = items or _xml_items(text, str(response.url))
    elif effective_kind == "csv" or "csv" in content_type:
        items = _csv_items(text, str(response.url))
    elif effective_kind in {"json", "json_api", "auto"} or "json" in content_type:
        items = _json_items(response.json(), str(response.url))
    elif effective_kind == "sitemap" or "sitemap" in content_type or "<urlset" in text[:500]:
        root = ET.fromstring(text)
        items = [_item("Sitemap entry", _text(node.text), "Discovered from sitemap.") for node in root.iter() if node.tag.rsplit("}", 1)[-1] == "loc" and _text(node.text)]
    else:
        title = re.search(r"<title[^>]*>(.*?)</title>", text, re.I | re.S)
        clean = _text(re.sub(r"<[^>]+>", " ", text))
        items = [_item(title.group(1) if title else str(response.url), str(response.url), clean)]
    return items, text

