"""Small connector registry used by the ingestion pipeline.

Each connector returns the same result shape. The ingestion service owns
storage, matching, and provenance; connectors only fetch and normalise data.
"""

import json
from dataclasses import dataclass
import httpx

from app.services.rss import FeedItem, fetch_feed, fetch_gdelt_events
from app.services.web import fetch_webpage
from app.services.public_data import fetch_gdacs, fetch_reliefweb, fetch_usgs, fetch_json_records
from app.services.universal import fetch_universal
from app.services.local_files import ingest_local_file
from app.services.media import fetch_media
from app.services.documents import normalize_document
from app.services.extended_ingestion import fetch_repository_events, normalize_telemetry


@dataclass
class ConnectorResult:
    items: list[FeedItem]
    etag: str | None = None
    last_modified: str | None = None
    raw_payload: str = ""


def collect_source(source, *, feed_fetcher=fetch_feed, gdelt_fetcher=fetch_gdelt_events, webpage_fetcher=fetch_webpage) -> ConnectorResult:
    kind = source["kind"]
    if kind == "gdelt":
        items = gdelt_fetcher()
        return ConnectorResult(items, raw_payload=json.dumps([item.__dict__ for item in items]))
    if kind == "webpage":
        item = webpage_fetcher(source["url"])
        return ConnectorResult([item], raw_payload=json.dumps(item.__dict__))
    if kind == "usgs":
        result = fetch_usgs(source["url"])
        return ConnectorResult(result.items, raw_payload=result.raw_payload)
    if kind == "gdacs":
        result = fetch_gdacs()
        return ConnectorResult(result.items, raw_payload=result.raw_payload)
    if kind == "reliefweb":
        result = fetch_reliefweb(appname=None)
        return ConnectorResult(result.items, raw_payload=result.raw_payload)
    if source["modality"] in {"audio", "video"}:
        items, raw_payload = fetch_media(source["url"])
        return ConnectorResult(items, raw_payload=raw_payload)
    if kind == "json_api":
        result = fetch_json_records(source["url"])
        return ConnectorResult(result.items, raw_payload=result.raw_payload)
    if kind in {"auto", "csv", "xml", "cap", "sitemap", "text", "markdown", "json"}:
        items, raw_payload = fetch_universal(source["url"], kind)
        return ConnectorResult(items, raw_payload=json.dumps({"source_url": source["url"], "items": [item.__dict__ for item in items], "raw": raw_payload}, ensure_ascii=False))
    if kind == "file":
        items, metadata = ingest_local_file(source["url"].removeprefix("file://"))
        return ConnectorResult(items, raw_payload=json.dumps({"metadata": metadata, "items": [item.__dict__ for item in items]}, ensure_ascii=False))
    if kind == "repository":
        items, raw_payload = fetch_repository_events(source["url"])
        return ConnectorResult(items, raw_payload=raw_payload)
    if kind == "calendar":
        response = httpx.get(source["url"], timeout=20, headers={"User-Agent": "Synoptic/0.1"})
        response.raise_for_status()
        items = normalize_document(response.content, filename="calendar.ics", source_url=source["url"], kind="ics")
        return ConnectorResult(items, raw_payload=response.text)
    if kind == "telemetry":
        response = httpx.get(source["url"], timeout=20, headers={"Accept": "application/json", "User-Agent": "Synoptic/0.1"})
        response.raise_for_status()
        payload = response.json()
        return ConnectorResult(normalize_telemetry(payload, source_url=source["url"]), raw_payload=response.text)
    response = feed_fetcher(
        source["url"],
        etag=source["etag"],
        last_modified=source["last_modified"],
    )
    return ConnectorResult(
        response.items,
        response.etag,
        response.last_modified,
        json.dumps([item.__dict__ for item in response.items]),
    )
