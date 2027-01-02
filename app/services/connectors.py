"""Small connector registry used by the ingestion pipeline.

Each connector returns the same result shape. The ingestion service owns
storage, matching, and provenance; connectors only fetch and normalise data.
"""

import json
from dataclasses import dataclass
import httpx
from urllib.parse import parse_qs, urlparse

from app.services.rss import FeedItem, fetch_feed, fetch_gdelt_events
from app.services.web import fetch_webpage
from app.services.public_data import (
    PublicDataConfigurationError,
    fetch_firms,
    fetch_gdacs,
    fetch_json_records,
    fetch_reliefweb,
    fetch_usgs,
    fetch_weather,
)
from app.services.universal import fetch_universal
from app.services.local_files import ingest_local_file
from app.services.media import fetch_media
from app.services.documents import normalize_document
from app.services.extended_ingestion import fetch_repository_events, normalize_telemetry
from app.services.network_policy import validate_public_http_url


@dataclass
class ConnectorResult:
    items: list[FeedItem]
    etag: str | None = None
    last_modified: str | None = None
    raw_payload: str = ""


def collect_source(source, *, feed_fetcher=fetch_feed, gdelt_fetcher=fetch_gdelt_events, webpage_fetcher=fetch_webpage) -> ConnectorResult:
    kind = source["kind"]
    if kind != "file":
        validate_public_http_url(source["url"])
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
    query = parse_qs(urlparse(source["url"]).query)
    if kind == "reliefweb":
        appname = query.get("appname", [None])[0]
        result = fetch_reliefweb(appname=appname)
        return ConnectorResult(result.items, raw_payload=result.raw_payload)
    if kind == "weather":
        try:
            latitude = float(query.get("latitude", query.get("lat", [None]))[0])
            longitude = float(query.get("longitude", query.get("lon", [None]))[0])
            forecast_days = int(query.get("forecast_days", [3])[0])
        except (KeyError, TypeError, ValueError, IndexError) as exc:
            raise PublicDataConfigurationError(
                "Weather sources require latitude/longitude (or lat/lon) and optional forecast_days query parameters"
            ) from exc
        result = fetch_weather(latitude=latitude, longitude=longitude, forecast_days=forecast_days)
        return ConnectorResult(result.items, raw_payload=result.raw_payload)
    if kind == "firms":
        try:
            map_key = query.get("map_key", [None])[0]
            bbox = tuple(float(query[key][0]) for key in ("west", "south", "east", "north"))
            days = int(query.get("days", [1])[0])
        except (KeyError, TypeError, ValueError, IndexError) as exc:
            raise PublicDataConfigurationError(
                "FIRMS sources require map_key, west, south, east, north, and optional days query parameters"
            ) from exc
        result = fetch_firms(map_key=map_key, bbox=bbox, days=days)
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
    if kind not in {"rss", "atom", "google_news"}:
        raise PublicDataConfigurationError(f"Unsupported connector kind: {kind}")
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
