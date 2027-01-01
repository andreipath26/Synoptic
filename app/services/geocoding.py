"""Explicit, inspectable geocoding through free Nominatim-compatible services."""

from __future__ import annotations

import os
from typing import Any

import httpx

from app.services.geospatial import validate_coordinates


class GeocodingError(ValueError):
    pass


def geocoder_url() -> str:
    return os.getenv("SYNOPTIC_GEOCODER_URL", "https://nominatim.openstreetmap.org").rstrip("/")


def geocode(query: str, *, country_codes: str | None = None, limit: int = 5, request_get: Any = None) -> list[dict[str, Any]]:
    query = str(query).strip()
    if not query:
        raise GeocodingError("query is required")
    if limit < 1 or limit > 20:
        raise GeocodingError("limit must be between 1 and 20")
    params: dict[str, Any] = {"q": query, "format": "jsonv2", "limit": limit, "addressdetails": 1}
    if country_codes:
        params["countrycodes"] = country_codes
    getter = request_get or httpx.get
    try:
        response = getter(f"{geocoder_url()}/search", params=params, headers={"Accept": "application/json", "User-Agent": "Synoptic/0.1 (self-hosted research workspace)"}, timeout=20)
    except Exception as exc:
        raise GeocodingError(f"geocoder unavailable: {exc}") from exc
    if response.status_code >= 400:
        raise GeocodingError(f"geocoder returned HTTP {response.status_code}")
    try:
        payload = response.json()
    except Exception as exc:
        raise GeocodingError("geocoder returned invalid JSON") from exc
    result = []
    for candidate in payload if isinstance(payload, list) else []:
        try:
            lat, lon = validate_coordinates(candidate.get("lat"), candidate.get("lon"))
        except (TypeError, ValueError):
            continue
        result.append({
            "display_name": candidate.get("display_name", query),
            "latitude": lat,
            "longitude": lon,
            "type": candidate.get("type"),
            "category": candidate.get("category"),
            "importance": candidate.get("importance"),
            "place_id": candidate.get("place_id"),
            "osm_type": candidate.get("osm_type"),
            "osm_id": candidate.get("osm_id"),
            "boundingbox": candidate.get("boundingbox"),
            "address": candidate.get("address", {}),
            "provider": "nominatim-compatible",
            "query": query,
            "verified": False,
            "verification_note": "Geocoder candidate; verify against independent source before treating as confirmed.",
        })
    return result
