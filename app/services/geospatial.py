"""Conservative geospatial primitives for Synoptic.

This module deliberately does not geocode.  A place name is a useful location
hint, but it is not evidence for a precise point on the earth.  Coordinates
are therefore only returned when they are explicitly present in the input.
The functions are dependency-free so they can be used on a small headless
installation and by ingestion code without an API key.
"""

from __future__ import annotations

import math
import re
from dataclasses import asdict, dataclass
from typing import Any, Iterable, Mapping, Sequence


class InvalidCoordinateError(ValueError):
    """Raised when a coordinate is outside WGS84 bounds or is not finite."""


@dataclass(frozen=True)
class Provenance:
    source: str
    method: str
    confidence: float
    locator: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class Coordinate:
    latitude: float
    longitude: float
    provenance: Provenance

    def __post_init__(self) -> None:
        validate_coordinates(self.latitude, self.longitude)

    def to_dict(self) -> dict[str, Any]:
        return {
            "latitude": self.latitude,
            "longitude": self.longitude,
            "provenance": self.provenance.to_dict(),
        }


@dataclass(frozen=True)
class LocationMention:
    text: str
    kind: str
    country_code: str | None
    country_iso3: str | None
    region_code: str | None
    latitude: float | None
    longitude: float | None
    confidence: float
    provenance: Provenance

    # Attribute aliases keep the result convenient for callers that only need
    # the normalized fields, while ``to_dict`` remains the serialization API.
    @property
    def source(self) -> str:
        return self.provenance.source

    @property
    def region(self) -> str | None:
        return self.region_code

    def __getitem__(self, key: str) -> Any:
        return self.to_dict()[key]

    def to_dict(self) -> dict[str, Any]:
        result = asdict(self)
        result["provenance"] = self.provenance.to_dict()
        return result


# Small, explicit ISO 3166-1 table.  It covers common aliases and all entries
# used by Synoptic's existing public-source fixtures without requiring a
# heavyweight country package at runtime.  Unknown values are not guessed.
_COUNTRIES: dict[str, tuple[str, str, str]] = {
    "AF": ("AFG", "Afghanistan", "afghanistan"),
    "AU": ("AUS", "Australia", "australia"),
    "AT": ("AUT", "Austria", "austria"),
    "BE": ("BEL", "Belgium", "belgium"),
    "BR": ("BRA", "Brazil", "brazil"),
    "CA": ("CAN", "Canada", "canada"),
    "CN": ("CHN", "China", "china"),
    "CU": ("CUB", "Cuba", "cuba"),
    "CZ": ("CZE", "Czechia", "czechia"),
    "DK": ("DNK", "Denmark", "denmark"),
    "EG": ("EGY", "Egypt", "egypt"),
    "FI": ("FIN", "Finland", "finland"),
    "FR": ("FRA", "France", "france"),
    "DE": ("DEU", "Germany", "germany"),
    "GR": ("GRC", "Greece", "greece"),
    "IN": ("IND", "India", "india"),
    "ID": ("IDN", "Indonesia", "indonesia"),
    "IR": ("IRN", "Iran", "iran",),
    "IQ": ("IRQ", "Iraq", "iraq"),
    "IE": ("IRL", "Ireland", "ireland"),
    "IL": ("ISR", "Israel", "israel"),
    "IT": ("ITA", "Italy", "italy"),
    "JP": ("JPN", "Japan", "japan"),
    "KE": ("KEN", "Kenya", "kenya"),
    "LB": ("LBN", "Lebanon", "lebanon"),
    "LU": ("LUX", "Luxembourg", "luxembourg"),
    "MX": ("MEX", "Mexico", "mexico"),
    "MA": ("MAR", "Morocco", "morocco"),
    "NL": ("NLD", "Netherlands", "netherlands",),
    "NZ": ("NZL", "New Zealand", "new zealand"),
    "NG": ("NGA", "Nigeria", "nigeria"),
    "NO": ("NOR", "Norway", "norway"),
    "PK": ("PAK", "Pakistan", "pakistan"),
    "PL": ("POL", "Poland", "poland"),
    "PT": ("PRT", "Portugal", "portugal"),
    "QA": ("QAT", "Qatar", "qatar"),
    "RO": ("ROU", "Romania", "romania"),
    "RU": ("RUS", "Russian Federation", "russia"),
    "SA": ("SAU", "Saudi Arabia", "saudi arabia"),
    "RS": ("SRB", "Serbia", "serbia"),
    "SG": ("SGP", "Singapore", "singapore"),
    "ZA": ("ZAF", "South Africa", "south africa"),
    "KR": ("KOR", "Republic of Korea", "south korea"),
    "ES": ("ESP", "Spain", "spain"),
    "SE": ("SWE", "Sweden", "sweden"),
    "CH": ("CHE", "Switzerland", "switzerland"),
    "SY": ("SYR", "Syrian Arab Republic", "syria"),
    "TR": ("TUR", "Türkiye", "turkey"),
    "UA": ("UKR", "Ukraine", "ukraine"),
    "AE": ("ARE", "United Arab Emirates", "united arab emirates"),
    "GB": ("GBR", "United Kingdom", "united kingdom"),
    "US": ("USA", "United States", "united states"),
    "VE": ("VEN", "Venezuela", "venezuela"),
}
_ISO3 = {value[0]: (key, value[1]) for key, value in _COUNTRIES.items()}
_ALIASES = {
    "usa": "US", "u.s.": "US", "u.s.a.": "US", "america": "US",
    "uk": "GB", "great britain": "GB", "britain": "GB",
    "russian federation": "RU", "iran (islamic republic of)": "IR",
    "türkiye": "TR", "turkiye": "TR", "czech republic": "CZ",
    "republic of korea": "KR", "korea, south": "KR",
}

# Deliberately limited administrative aliases.  These are labels, not
# coordinates; callers must supply geometry separately if they need it.
_REGIONS = {
    "california": ("US-CA", "California"),
    "texas": ("US-TX", "Texas"),
    "new york": ("US-NY", "New York"),
    "ile-de-france": ("FR-IDF", "Île-de-France"),
    "île-de-france": ("FR-IDF", "Île-de-France"),
    "bavaria": ("DE-BY", "Bavaria"),
    "england": ("GB-ENG", "England"),
    "scotland": ("GB-SCT", "Scotland"),
    "kyiv oblast": ("UA-32", "Kyiv Oblast"),
    "donetsk oblast": ("UA-14", "Donetsk Oblast"),
    "crimea": ("UA-43", "Crimea"),
}


def _confidence(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def normalize_country(value: Any, *, source: str = "input", confidence: float = 1.0) -> dict[str, Any] | None:
    """Normalize an ISO-2, ISO-3, or known country name without guessing.

    Returns ``None`` for an unknown or ambiguous value.  ``source`` records
    where the label came from; it is never treated as a quality score.
    """
    if value is None:
        return None
    raw = str(value).strip()
    if not raw:
        return None
    key = raw.casefold().replace("_", " ")
    iso2 = key.upper() if len(key) == 2 and key.upper() in _COUNTRIES else _ALIASES.get(key)
    if iso2 is None and len(key) == 3 and key.upper() in _ISO3:
        iso2 = _ISO3[key.upper()][0]
    if iso2 is None:
        for candidate, record in _COUNTRIES.items():
            if key == record[2] or key == record[1].casefold():
                iso2 = candidate
                break
    if iso2 is None:
        return None
    iso3, name, _ = _COUNTRIES[iso2]
    return {"iso2": iso2, "iso3": iso3, "name": name, "confidence": _confidence(confidence), "source": source}


def normalize_region(value: Any, *, country_code: str | None = None, source: str = "input", confidence: float = 1.0) -> dict[str, Any] | None:
    """Normalize an explicit ISO-3166-2 code or a small known region alias."""
    if value is None or not str(value).strip():
        return None
    raw = str(value).strip()
    upper = raw.upper()
    if re.fullmatch(r"[A-Z]{2}-[A-Z0-9]{1,3}", upper):
        if country_code and not upper.startswith(country_code.upper() + "-"):
            return None
        return {"code": upper, "name": raw, "country_code": upper[:2], "confidence": _confidence(confidence), "source": source}
    record = _REGIONS.get(raw.casefold())
    if not record:
        return None
    code, name = record
    if country_code and code[:2] != country_code.upper():
        return None
    return {"code": code, "name": name, "country_code": code[:2], "confidence": _confidence(confidence), "source": source}


def validate_coordinates(latitude: Any, longitude: Any) -> tuple[float, float]:
    """Validate and return finite WGS84 latitude/longitude values."""
    try:
        lat, lon = float(latitude), float(longitude)
    except (TypeError, ValueError) as exc:
        raise InvalidCoordinateError("Coordinates must be numeric") from exc
    if not math.isfinite(lat) or not math.isfinite(lon) or not -90 <= lat <= 90 or not -180 <= lon <= 180:
        raise InvalidCoordinateError("Coordinates must be finite WGS84 latitude/longitude values")
    return lat, lon


_DECIMAL_COORD = re.compile(
    r"(?P<lat>[+-]?\d{1,2}(?:\.\d+)?)\s*[,; ]\s*(?P<lon>[+-]?\d{1,3}(?:\.\d+)?)"
)
_LABELLED_COORD = re.compile(
    r"(?:lat(?:itude)?\s*[:=]\s*(?P<lat>[+-]?\d+(?:\.\d+)?)).{0,30}?(?:lon(?:gitude)?\s*[:=]\s*(?P<lon>[+-]?\d+(?:\.\d+)?))",
    re.I | re.S,
)
_DMS = re.compile(
    r"(?P<latd>\d{1,2})[°\s]+(?P<latm>\d{1,2})['′\s]+(?P<lats>\d+(?:\.\d+)?)['\"″]?\s*(?P<lath>[NS]).{0,20}?"
    r"(?P<lond>\d{1,3})[°\s]+(?P<lonm>\d{1,2})['′\s]+(?P<lons>\d+(?:\.\d+)?)['\"″]?\s*(?P<lonh>[EW])",
    re.I | re.S,
)


def _dms(degrees: str, minutes: str, seconds: str, hemisphere: str) -> float:
    value = float(degrees) + float(minutes) / 60 + float(seconds) / 3600
    return -value if hemisphere.upper() in {"S", "W"} else value


def extract_locations(text: str, *, source: str = "text", locator: str | None = None) -> list[LocationMention]:
    """Extract explicit coordinates and unambiguous country/region labels.

    Named locations intentionally have no coordinates.  A generic city name,
    landmark, or vague phrase is not geocoded and is not promoted to a point.
    """
    if not text:
        return []
    result: list[LocationMention] = []
    seen: set[tuple[Any, ...]] = set()

    def add(mention: LocationMention) -> None:
        key = (mention.kind, mention.text.casefold(), mention.latitude, mention.longitude, mention.country_code, mention.region_code)
        if key not in seen:
            seen.add(key)
            result.append(mention)

    for match in _DMS.finditer(text):
        lat = _dms(match["latd"], match["latm"], match["lats"], match["lath"])
        lon = _dms(match["lond"], match["lonm"], match["lons"], match["lonh"])
        try:
            validate_coordinates(lat, lon)
        except InvalidCoordinateError:
            continue
        add(LocationMention(match.group(0), "coordinate", None, None, None, lat, lon, 0.99, Provenance(source, "explicit_dms", 0.99, locator)))

    patterns = [(_LABELLED_COORD, "explicit_labelled", 1.0), (_DECIMAL_COORD, "explicit_decimal", 1.0)]
    for pattern, method, confidence in patterns:
        for match in pattern.finditer(text):
            try:
                lat, lon = validate_coordinates(match["lat"], match["lon"])
            except InvalidCoordinateError:
                continue
            add(LocationMention(match.group(0), "coordinate", None, None, None, lat, lon, confidence, Provenance(source, method, confidence, locator)))

    for iso2, (iso3, name, alias) in _COUNTRIES.items():
        for match in re.finditer(r"(?<![\w-])" + re.escape(alias) + r"(?![\w-])", text, re.I):
            add(LocationMention(match.group(0), "country", iso2, iso3, None, None, None, 0.88, Provenance(source, "explicit_country_name", 0.88, locator)))
    for key, (code, name) in _REGIONS.items():
        for match in re.finditer(r"(?<![\w-])" + re.escape(key) + r"(?![\w-])", text, re.I):
            add(LocationMention(match.group(0), "region", code[:2], _COUNTRIES.get(code[:2], (None,))[0] if code[:2] in _COUNTRIES else None, code, None, None, 0.82, Provenance(source, "explicit_region_name", 0.82, locator)))
    return result


def haversine_distance_km(first: Sequence[float], second: Sequence[float]) -> float:
    """Return great-circle distance between ``(lat, lon)`` pairs in km."""
    lat1, lon1 = validate_coordinates(first[0], first[1])
    lat2, lon2 = validate_coordinates(second[0], second[1])
    radius = 6371.0088
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi, dlambda = math.radians(lat2 - lat1), math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    return radius * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def haversine_km(first: Sequence[float], second: Sequence[float]) -> float:
    """Compatibility alias for the public distance helper."""
    return haversine_distance_km(first, second)


def inside_radius(point: Sequence[float], center: Sequence[float], radius_km: float) -> bool:
    """Return whether ``point`` lies within a radius around ``center``."""
    if float(radius_km) < 0:
        raise ValueError("radius_km must be non-negative")
    return haversine_distance_km(point, center) <= float(radius_km)


def normalize_location(value: Mapping[str, Any]) -> dict[str, Any]:
    """Validate an explicit location record without geocoding its name.

    This helper is intentionally strict: if coordinates are supplied they
    must be valid; a name alone remains unresolved and receives no point.
    """
    result = dict(value)
    if result.get("latitude") is not None or result.get("longitude") is not None:
        lat, lon = validate_coordinates(result.get("latitude"), result.get("longitude"))
        result["latitude"], result["longitude"] = lat, lon
    if result.get("country") and not result.get("country_code"):
        normalized = normalize_country(result["country"], source=str(result.get("source", "input")))
        if normalized:
            result["country_code"] = normalized["iso2"]
            result["country_iso3"] = normalized["iso3"]
    return result


def distance_to_geofence_km(point: Sequence[float], geofence: Mapping[str, Any] | Sequence[Sequence[float]]) -> float:
    """Distance from a point to a circular or polygon geofence boundary.

    A circle is ``{"center": (lat, lon), "radius_km": n}``; its result is
    zero when the point is inside.  A polygon is an iterable of ``(lat, lon)``
    vertices and uses the nearest edge approximation.
    """
    validate_coordinates(point[0], point[1])
    if isinstance(geofence, Mapping):
        center = geofence.get("center")
        radius = float(geofence.get("radius_km", 0))
        if not center or radius < 0:
            raise ValueError("A circular geofence needs a non-negative radius_km and center")
        return max(0.0, haversine_distance_km(point, center) - radius)
    vertices = list(geofence)
    if len(vertices) < 2:
        raise ValueError("A polygon geofence needs at least two vertices")
    distances = [haversine_distance_km(point, vertex) for vertex in vertices]
    distances += [haversine_distance_km(point, vertex) for vertex in vertices[1:]]
    return min(distances)


def within_geofence(point: Sequence[float], geofence: Mapping[str, Any] | Sequence[Sequence[float]]) -> bool:
    """Return whether a point is inside a circle or a closed polygon."""
    validate_coordinates(point[0], point[1])
    if isinstance(geofence, Mapping):
        center = geofence.get("center")
        radius = float(geofence.get("radius_km", -1))
        return bool(center) and radius >= 0 and haversine_distance_km(point, center) <= radius
    vertices = list(geofence)
    if len(vertices) < 3:
        return False
    x, y = float(point[1]), float(point[0])
    inside = False
    for a, b in zip(vertices, vertices[1:] + vertices[:1]):
        ax, ay = float(a[1]), float(a[0])
        bx, by = float(b[1]), float(b[0])
        if (ay > y) != (by > y) and x < (bx - ax) * (y - ay) / (by - ay) + ax:
            inside = not inside
    return inside
