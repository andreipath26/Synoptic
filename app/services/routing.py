"""Free-first routing and route-plan normalization for Synoptic.

The default backend is OSRM-compatible and can be self-hosted.  Synoptic never
turns a straight line into a navigable route: if a routing backend is down, the
API reports that honestly and callers can still use the separate awareness
overlay over their supplied waypoints.
"""

from __future__ import annotations

import os
from typing import Any, Mapping, Sequence

import httpx

from app.services.geospatial import validate_coordinates


class RoutingError(ValueError):
    """A routing request could not be completed or was invalid."""


def normalize_waypoints(value: Any) -> list[tuple[float, float]]:
    if not isinstance(value, Sequence) or isinstance(value, (str, bytes)) or len(value) < 2:
        raise RoutingError("waypoints must contain at least two [latitude, longitude] pairs")
    result: list[tuple[float, float]] = []
    for point in value:
        if not isinstance(point, Sequence) or isinstance(point, (str, bytes)) or len(point) != 2:
            raise RoutingError("each waypoint must be [latitude, longitude]")
        lat, lon = validate_coordinates(point[0], point[1])
        result.append((lat, lon))
    return result


def router_base_url() -> str:
    return os.getenv("SYNOPTIC_ROUTING_URL", "https://router.project-osrm.org").rstrip("/")


def fetch_route(
    waypoints: Sequence[Sequence[float]],
    *,
    profile: str = "driving",
    alternatives: bool = True,
    request_get: Any = None,
    base_url: str | None = None,
) -> dict[str, Any]:
    """Fetch an OSRM-compatible route and return a provider-neutral result."""
    points = normalize_waypoints(waypoints)
    if profile not in {"driving", "walking", "cycling"}:
        raise RoutingError("profile must be driving, walking, or cycling")
    coordinates = ";".join(f"{lon},{lat}" for lat, lon in points)
    url = f"{(base_url or router_base_url()).rstrip('/')}/route/v1/{profile}/{coordinates}"
    params = {
        "overview": "full",
        "geometries": "geojson",
        "steps": "true",
        "alternatives": "true" if alternatives else "false",
    }
    getter = request_get or httpx.get
    try:
        response = getter(url, params=params, headers={"Accept": "application/json", "User-Agent": "Synoptic/0.1"}, timeout=30)
    except Exception as exc:
        raise RoutingError(f"routing backend unavailable: {exc}") from exc
    if response.status_code >= 400:
        raise RoutingError(f"routing backend returned HTTP {response.status_code}")
    try:
        payload = response.json()
    except Exception as exc:
        raise RoutingError("routing backend returned invalid JSON") from exc
    if payload.get("code") != "Ok" or not payload.get("routes"):
        raise RoutingError(str(payload.get("message") or payload.get("code") or "no route found"))
    normalized_routes = []
    for index, route in enumerate(payload["routes"]):
        geometry = route.get("geometry") or {}
        normalized_routes.append({
            "index": index,
            "distance_m": float(route.get("distance", 0)),
            "duration_s": float(route.get("duration", 0)),
            "geometry": geometry,
            "legs": route.get("legs", []),
            "weight_name": route.get("weight_name"),
        })
    return {
        "provider": "osrm-compatible",
        "backend_url": (base_url or router_base_url()),
        "profile": profile,
        "waypoints": [{"latitude": lat, "longitude": lon} for lat, lon in points],
        "routes": normalized_routes,
        "code": payload.get("code"),
    }
