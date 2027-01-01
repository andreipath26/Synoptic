"""Free-first public-data connectors from the documented source pack."""

import csv
import io
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable

import httpx

from app.services.rss import _hash_item


class PublicDataConfigurationError(ValueError):
    pass


@dataclass(frozen=True)
class ConnectorSpec:
    name: str
    description: str
    works_without_credentials: bool
    required_free_credentials: tuple[str, ...] = ()
    free_first: bool = True


@dataclass
class PublicObservation:
    connector: str
    title: str
    url: str
    summary: str = ""
    published_at: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    country_codes: list[str] = field(default_factory=list)
    category: str = "public_data"
    source_name: str | None = None
    properties: dict[str, Any] = field(default_factory=dict)

    @property
    def content_hash(self) -> str:
        return _hash_item(self.url, self.title, self.summary)


@dataclass
class PublicDataResult:
    connector: str
    items: list[PublicObservation]
    credentials_required: tuple[str, ...] = ()
    raw_payload: str = ""


def connector_specs() -> tuple[ConnectorSpec, ...]:
    return (
        ConnectorSpec("gdacs", "Global disaster alerts", True),
        ConnectorSpec("usgs", "Global earthquake observations", True),
        ConnectorSpec("weather", "Open-Meteo weather and forecasts", True),
        ConnectorSpec("reliefweb", "Humanitarian reports and situation updates", False, ("appname",)),
        ConnectorSpec("firms", "NASA active-fire detections", False, ("map_key",)),
    )


def _request(url: str, *, params=None, request_get: Callable | None = None):
    request_get = request_get or httpx.get
    response = request_get(url, params=params, timeout=30.0, follow_redirects=True, headers={"User-Agent": "Synoptic/0.1 (+https://github.com/andreipath26/Synoptic)"})
    response.raise_for_status()
    return response


def _iso_epoch(value: Any) -> str | None:
    if value in (None, ""):
        return None
    return datetime.fromtimestamp(float(value) / 1000, timezone.utc).isoformat()


def normalize_gdacs(payload: dict[str, Any]) -> list[PublicObservation]:
    items = []
    for feature in payload.get("features", []):
        props = feature.get("properties", {})
        coords = (feature.get("geometry") or {}).get("coordinates") or []
        if len(coords) < 2:
            continue
        event_id = str(props.get("eventid") or feature.get("id") or len(items))
        title = str(props.get("name") or props.get("eventtype") or "GDACS event")
        url = str(props.get("url") or f"https://www.gdacs.org/report.aspx?eventid={event_id}")
        items.append(PublicObservation("gdacs", title, url, json.dumps(props, ensure_ascii=False), props.get("eventdate"), float(coords[1]), float(coords[0]), [str(props["countrycode"])] if props.get("countrycode") else [], "disaster", "GDACS", props))
    return items


def fetch_gdacs(*, params: dict[str, Any] | None = None, request_get: Callable | None = None) -> PublicDataResult:
    url = "https://www.gdacs.org/gdacsapi/api/events/geteventlist/SEARCH"
    response = _request(url, params=params or {}, request_get=request_get)
    payload = response.json()
    return PublicDataResult("gdacs", normalize_gdacs(payload), raw_payload=json.dumps(payload, ensure_ascii=False))


def normalize_usgs(payload: dict[str, Any]) -> list[PublicObservation]:
    items = []
    for feature in payload.get("features", []):
        props = feature.get("properties", {})
        coords = (feature.get("geometry") or {}).get("coordinates") or []
        if len(coords) < 2:
            continue
        url = str(props.get("url") or f"https://earthquake.usgs.gov/earthquakes/eventpage/{feature.get('id', len(items))}")
        title = str(props.get("title") or "USGS earthquake")
        items.append(PublicObservation("usgs", title, url, str(props.get("place") or ""), _iso_epoch(props.get("time")), float(coords[1]), float(coords[0]), [], "earthquake", "USGS", props))
    return items


def fetch_usgs(url: str = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_hour.geojson", *, request_get: Callable | None = None) -> PublicDataResult:
    response = _request(url, request_get=request_get)
    payload = response.json()
    return PublicDataResult("usgs", normalize_usgs(payload), raw_payload=json.dumps(payload, ensure_ascii=False))


def normalize_reliefweb(payload: dict[str, Any]) -> list[PublicObservation]:
    items = []
    for record in payload.get("data", []):
        fields = record.get("fields", record)
        title = str(fields.get("title") or "ReliefWeb report")
        url = str(fields.get("url_alias") or fields.get("url") or f"https://reliefweb.int/node/{record.get('id', len(items))}")
        country = fields.get("primary_country") or {}
        countries = [str(country.get("iso3"))] if isinstance(country, dict) and country.get("iso3") else []
        source = fields.get("source") or []
        source_name = source[0].get("name") if isinstance(source, list) and source and isinstance(source[0], dict) else None
        date = fields.get("date") or {}
        published = date.get("created") if isinstance(date, dict) else date
        props = {key: value for key, value in fields.items() if key not in {"body", "body-html"}}
        items.append(PublicObservation("reliefweb", title, url, str(fields.get("body") or fields.get("description") or ""), str(published) if published else None, None, None, countries, "humanitarian", source_name, props))
    return items


def fetch_reliefweb(*, appname: str | None, request_get: Callable | None = None) -> PublicDataResult:
    if not appname:
        raise PublicDataConfigurationError("ReliefWeb requires the free appname parameter")
    url = "https://api.reliefweb.int/v1/reports"
    response = _request(url, params={"appname": appname, "limit": 100}, request_get=request_get)
    payload = response.json()
    return PublicDataResult("reliefweb", normalize_reliefweb(payload), ("appname",), json.dumps(payload, ensure_ascii=False))


def normalize_firms_csv(payload: str) -> list[PublicObservation]:
    items = []
    for row in csv.DictReader(io.StringIO(payload)):
        try:
            lat, lon = float(row["latitude"]), float(row["longitude"])
        except (KeyError, TypeError, ValueError):
            continue
        date = row.get("acq_date", "")
        time_value = row.get("acq_time", "0000").zfill(4)
        published = f"{date}T{time_value[:2]}:{time_value[2:4]}:00+00:00" if date else None
        title = f"Active fire at {lat:.4f}, {lon:.4f}"
        items.append(PublicObservation("firms", title, "https://firms.modaps.eosdis.nasa.gov/", "NASA FIRMS active-fire detection", published, lat, lon, [], "active_fire", "NASA FIRMS", dict(row)))
    return items


def fetch_firms(*, map_key: str | None, bbox: tuple[float, float, float, float] = (-180, -90, 180, 90), days: int = 1, request_get: Callable | None = None) -> PublicDataResult:
    if not map_key:
        raise PublicDataConfigurationError("NASA FIRMS requires the free MAP_KEY")
    west, south, east, north = bbox
    url = f"https://firms.modaps.eosdis.nasa.gov/api/area/csv/{map_key}/VIIRS_SNPP_NRT/{west},{south},{east},{north}/{days}"
    response = _request(url, request_get=request_get)
    return PublicDataResult("firms", normalize_firms_csv(response.text), ("map_key",), response.text)


def normalize_weather(payload: dict[str, Any], *, source_url: str) -> list[PublicObservation]:
    lat, lon = payload.get("latitude"), payload.get("longitude")
    items = []
    current = payload.get("current") or {}
    if current:
        items.append(PublicObservation("weather", f"Weather now at {lat}, {lon}", source_url, json.dumps(current), current.get("time"), lat, lon, [], "weather_current", "Open-Meteo", current))
    hourly = payload.get("hourly") or {}
    for index, timestamp in enumerate(hourly.get("time") or []):
        props = {key: values[index] for key, values in hourly.items() if key != "time" and isinstance(values, list) and index < len(values)}
        items.append(PublicObservation("weather", f"Weather forecast at {lat}, {lon}", source_url, json.dumps(props), timestamp, lat, lon, [], "weather_forecast", "Open-Meteo", props))
    return items


def fetch_weather(*, latitude: float, longitude: float, forecast_days: int = 3, request_get: Callable | None = None) -> PublicDataResult:
    if not -90 <= latitude <= 90 or not -180 <= longitude <= 180:
        raise ValueError("Coordinates must be valid WGS84 latitude/longitude")
    url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude": latitude, "longitude": longitude, "current": "temperature_2m,wind_speed_10m", "hourly": "temperature_2m,precipitation", "forecast_days": forecast_days}
    response = _request(url, params=params, request_get=request_get)
    payload = response.json()
    return PublicDataResult("weather", normalize_weather(payload, source_url=url), raw_payload=json.dumps(payload, ensure_ascii=False))


def fetch_json_records(url: str, *, records_path: str = "data", request_get: Callable | None = None) -> PublicDataResult:
    response = _request(url, request_get=request_get)
    payload = response.json()
    records: Any = payload
    requested_path = tuple(filter(None, records_path.split(".")))
    # APIs disagree on whether records live under data, results, items,
    # records, features, entries, or an Elasticsearch-style hits envelope.
    if isinstance(payload, list):
        records = payload
    elif requested_path != ("data",) or "data" in payload:
        for part in requested_path:
            records = records.get(part, []) if isinstance(records, dict) else []
    elif isinstance(payload, dict):
        for key in ("results", "items", "records", "features", "entries", "hits"):
            if isinstance(payload.get(key), list):
                records = payload[key]
                break
            if key == "hits" and isinstance(payload.get(key), dict) and isinstance(payload[key].get("hits"), list):
                records = payload[key]["hits"]
                break
    if not isinstance(records, list):
        records = []
    items = []
    for i, record in enumerate(records):
        if not isinstance(record, dict):
            continue
        record = record.get("_source", record) if isinstance(record.get("_source"), dict) else record
        title = record.get("title") or record.get("name") or record.get("label") or record.get("id") or f"Record {i + 1}"
        item_url = record.get("url") or record.get("link") or record.get("landingPage") or record.get("homepage") or f"{url}#record-{i + 1}"
        summary = record.get("summary") or record.get("description") or record.get("notes") or ""
        published = record.get("published_at") or record.get("published") or record.get("date") or record.get("updated")
        items.append(PublicObservation("json_api", str(title), str(item_url), str(summary), published, properties=record))
    return PublicDataResult("json_api", items, raw_payload=json.dumps(payload, ensure_ascii=False))

