"""Live, free-first directories that expose thousands of public sources.

The seed catalog contains curated connectors.  This module is the scalable
directory layer: it searches public registries at request time and returns
normalised source candidates without copying an entire registry into the
repository.  Registry records are metadata only until the user adds one.
"""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from typing import Any, Iterable, Mapping
from urllib.parse import quote, urlparse

import httpx


USER_AGENT = "Synoptic/0.1 (+https://github.com/andreipath26/Synoptic)"


@dataclass(frozen=True)
class DirectorySpec:
    id: str
    name: str
    endpoint: str
    families: tuple[str, ...]
    description: str
    estimated_records: str
    requires_api_key: bool = False


DIRECTORIES: tuple[DirectorySpec, ...] = (
    DirectorySpec(
        "open-data-inception",
        "Open Data Inception",
        "https://data.opendatasoft.com/api/explore/v2.1/catalog/datasets/open-data-sources%40public/records",
        ("government", "economic", "environment", "public-health", "science", "geospatial", "events"),
        "Global directory of open-data portals.",
        "2,600+ portals",
    ),
    DirectorySpec(
        "datashades-ckan",
        "Datashades CKAN portal registry",
        "https://datashades.info/api/portal/list",
        ("government", "economic", "environment", "public-health", "science", "geospatial"),
        "Public registry of CKAN data portals and their dataset counts.",
        "900+ portals",
    ),
    DirectorySpec(
        "hdx-datasets",
        "Humanitarian Data Exchange",
        "https://data.humdata.org/api/3/action/package_search",
        ("humanitarian", "public-health", "disaster", "geospatial", "economic"),
        "Humanitarian datasets from international and local organisations.",
        "18,000+ datasets",
    ),
    DirectorySpec(
        "data-gov-datasets",
        "Data.gov dataset catalog",
        "https://catalog.data.gov/api/3/action/package_search",
        ("government", "economic", "environment", "public-health", "science", "geospatial"),
        "US federal, state, local, and tribal public dataset metadata.",
        "300,000+ datasets",
    ),
    DirectorySpec(
        "zenodo-records",
        "Zenodo research and data records",
        "https://zenodo.org/api/records",
        ("science", "research", "software", "geospatial", "events"),
        "Open research outputs, datasets, and software records.",
        "millions of records",
    ),
    DirectorySpec(
        "openalex-works",
        "OpenAlex scholarly graph",
        "https://api.openalex.org/works",
        ("science", "research", "knowledge"),
        "Open scholarly works, institutions, authors, and topics.",
        "250M+ works",
    ),
    DirectorySpec(
        "crossref-works",
        "Crossref scholarly metadata",
        "https://api.crossref.org/works",
        ("science", "research", "knowledge"),
        "Public DOI and publication metadata from global registrants.",
        "150M+ records",
    ),
    DirectorySpec(
        "huggingface-datasets",
        "Hugging Face datasets",
        "https://huggingface.co/api/datasets",
        ("science", "research", "software", "knowledge"),
        "Public machine-learning and research dataset directory.",
        "100,000+ datasets",
    ),
    DirectorySpec(
        "data-europa",
        "European Data Portal",
        "https://data.europa.eu/api/hub/search/datasets",
        ("government", "economic", "environment", "public-health", "science", "geospatial"),
        "European public datasets and data services.",
        "millions of datasets",
    ),
    DirectorySpec(
        "data-gouv-fr",
        "data.gouv.fr",
        "https://www.data.gouv.fr/api/1/datasets/",
        ("government", "economic", "environment", "public-health", "science", "geospatial"),
        "French public datasets, portals, and data services.",
        "tens of thousands of datasets",
    ),
    DirectorySpec(
        "openaire-graph",
        "OpenAIRE Graph",
        "https://api.openaire.eu/graph/v3/research-products",
        ("science", "research", "knowledge", "software"),
        "Open scholarly products, datasets, software, projects, and organisations.",
        "400M+ research products",
    ),
    DirectorySpec(
        "datacite-dois",
        "DataCite research outputs",
        "https://api.datacite.org/dois",
        ("science", "research", "knowledge", "software", "geospatial"),
        "Public metadata for datasets, software, and other research outputs.",
        "millions of registered outputs",
    ),
    DirectorySpec(
        "gbif-datasets",
        "GBIF dataset registry",
        "https://api.gbif.org/v1/dataset/search",
        ("science", "research", "environment", "geospatial", "knowledge"),
        "Global biodiversity datasets and publishing organisations.",
        "tens of thousands of datasets",
    ),
    DirectorySpec(
        "openml-datasets",
        "OpenML datasets",
        "https://www.openml.org/api/v1/json/data/list",
        ("science", "research", "software", "knowledge"),
        "Open machine-learning datasets and benchmark metadata.",
        "thousands of datasets",
    ),
    DirectorySpec(
        "europe-pmc",
        "Europe PMC",
        "https://www.ebi.ac.uk/europepmc/webservices/rest/search",
        ("public-health", "science", "research", "knowledge"),
        "Life-science publications, preprints, and biomedical metadata.",
        "millions of publications",
    ),
    DirectorySpec(
        "nasa-earthdata",
        "NASA Earthdata Common Metadata Repository",
        "https://cmr.earthdata.nasa.gov/search/granules.json",
        ("environment", "geospatial", "science", "disaster", "events"),
        "Earth-observation, climate, weather, and geospatial data granules.",
        "millions of granules",
    ),
    DirectorySpec(
        "common-crawl",
        "Common Crawl index",
        "https://index.commoncrawl.org/CC-MAIN-2025-30-index",
        ("knowledge", "research", "software", "events"),
        "Open web crawl indexes for reproducible research and discovery.",
        "billions of indexed pages",
    ),
    DirectorySpec(
        "internet-archive",
        "Internet Archive advanced search",
        "https://archive.org/advancedsearch.php",
        ("knowledge", "science", "research", "events"),
        "Public archive metadata for books, media, software, and documents.",
        "hundreds of millions of records",
    ),
)


def directory_metadata() -> dict[str, Any]:
    return {
        "directory_count": len(DIRECTORIES),
        "estimated_records": "thousands to millions; live registry counts vary",
        "free_first": True,
        "directories": [asdict(directory) for directory in DIRECTORIES],
    }


def _text(value: Any) -> str:
    return str(value or "").strip()


def _slug(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-")[:80] or "source"


def _url(value: Any) -> str:
    candidate = _text(value)
    if not candidate:
        return ""
    if not candidate.startswith(("http://", "https://")):
        candidate = f"https://{candidate}"
    parsed = urlparse(candidate)
    return candidate if parsed.scheme in {"http", "https"} and parsed.netloc else ""


def _record_fields(record: Mapping[str, Any]) -> Mapping[str, Any]:
    fields = record.get("fields")
    return fields if isinstance(fields, Mapping) else record


def _candidate(provider: DirectorySpec, record: Mapping[str, Any], index: int, family: str | None = None) -> dict[str, Any] | None:
    fields = _record_fields(record)
    name = _text(fields.get("name") or fields.get("title") or fields.get("portal_name") or fields.get("dataset_name"))
    url = _url(fields.get("url") or fields.get("website") or fields.get("site_url") or fields.get("landing_page") or fields.get("homepage") or fields.get("link"))
    identifier = _text(fields.get("id") or fields.get("key") or fields.get("identifier") or fields.get("doi") or fields.get("pmid") or fields.get("did"))
    if not url and identifier:
        if provider.id == "gbif-datasets":
            url = f"https://www.gbif.org/dataset/{identifier}"
        elif provider.id in {"datacite-dois", "crossref-works"}:
            url = f"https://doi.org/{identifier.removeprefix('https://doi.org/')}"
        elif provider.id == "openalex-works":
            url = identifier if identifier.startswith("http") else f"https://openalex.org/{identifier}"
        elif provider.id == "europe-pmc":
            url = f"https://europepmc.org/article/MED/{identifier}"
        elif provider.id == "openml-datasets":
            url = f"https://www.openml.org/d/{identifier}"
        elif provider.id == "internet-archive":
            url = f"https://archive.org/details/{identifier}"
    if not url:
        domain = _text(fields.get("domain") or fields.get("host"))
        url = _url(domain)
    if not url:
        return None
    name = name or urlparse(url).netloc
    selected_family = family or provider.families[0]
    country = _text(fields.get("country") or fields.get("country_name")) or None
    summary = _text(fields.get("description") or fields.get("notes") or fields.get("about"))
    source_id = f"directory-{provider.id}-{_slug(name)}-{index}"
    return {
        "id": source_id,
        "name": name[:240],
        "url": url,
        "kind": "webpage",
        "modality": "structured",
        "publisher_country": country,
        "coverage_countries": [country] if country else ["global"],
        "coverage_regions": ["world"],
        "languages": ["en"],
        "source_category": selected_family,
        "source_family": selected_family,
        "data_role": "dataset" if "dataset" in provider.id or "data" in provider.id else "directory",
        "access_mode": "on-demand",
        "primary_source": True,
        "public_access": True,
        "requires_api_key": provider.requires_api_key,
        "description": summary[:1000] or provider.description,
        "tags": [provider.id, selected_family, "directory"],
        "discovery_queries": [selected_family, provider.name],
        "directory": provider.id,
    }


def _request(provider: DirectorySpec, query: str, limit: int, request_get: Any = None) -> Any:
    request_get = request_get or httpx.get
    params: dict[str, Any] = {"limit": min(limit, 100)}
    if provider.id in {"hdx-datasets", "data-gov-datasets"}:
        params = {"q": query, "rows": min(limit, 100)}
    elif provider.id == "zenodo-records":
        params = {"q": query, "size": min(limit, 100)}
    elif provider.id == "openalex-works":
        params = {"search": query, "per-page": min(limit, 100)} if query else {"per-page": min(limit, 100)}
    elif provider.id == "crossref-works":
        params = {"query": query, "rows": min(limit, 100)}
    elif provider.id == "huggingface-datasets":
        params = {"search": query, "limit": min(limit, 100)}
    elif provider.id == "data-europa":
        params = {"q": query, "limit": min(limit, 100)}
    elif provider.id == "data-gouv-fr":
        params = {"q": query, "page_size": min(limit, 100)}
    elif provider.id == "openaire-graph":
        params = {"keywords": query, "size": min(limit, 100)}
    elif provider.id == "datacite-dois":
        params = {"query": query, "page[size]": min(limit, 100)}
    elif provider.id == "gbif-datasets":
        params = {"q": query, "limit": min(limit, 100)}
    elif provider.id == "openml-datasets":
        params = {"offset": 0, "limit": min(limit, 100)}
    elif provider.id == "europe-pmc":
        params = {"query": query or "OPEN_ACCESS:Y", "format": "json", "pageSize": min(limit, 100)}
    elif provider.id == "nasa-earthdata":
        params = {"keyword": query, "page_size": min(limit, 100)}
    elif provider.id == "common-crawl":
        params = {"url": query or "*", "output": "json", "matchType": "domain", "limit": min(limit, 100)}
    elif provider.id == "internet-archive":
        params = {"q": query or "mediatype:collection", "fl[]": ["title", "identifier", "description"], "output": "json", "rows": min(limit, 100)}
    response = request_get(provider.endpoint, params=params, timeout=20.0, follow_redirects=True, headers={"User-Agent": USER_AGENT})
    response.raise_for_status()
    return response.json()


def _records(provider: DirectorySpec, payload: Any) -> list[Mapping[str, Any]]:
    if isinstance(payload, list):
        return [item for item in payload if isinstance(item, Mapping)]
    if not isinstance(payload, Mapping):
        return []
    for key in ("results", "records", "result", "data", "items"):
        value = payload.get(key)
        if isinstance(value, list):
            return [item for item in value if isinstance(item, Mapping)]
        if isinstance(value, Mapping):
            nested = value.get("results") or value.get("records") or value.get("items")
            if isinstance(nested, list):
                return [item for item in nested if isinstance(item, Mapping)]
    return []


def search_directories(
    query: str = "",
    *,
    families: Iterable[str] = (),
    registries: Iterable[str] = (),
    limit: int = 50,
    request_get: Any = None,
) -> dict[str, Any]:
    family_filters = {str(value).casefold().strip() for value in families if str(value).strip()}
    registry_filters = {str(value).casefold().strip() for value in registries if str(value).strip()}
    selected = [
        provider for provider in DIRECTORIES
        if (not registry_filters or provider.id in registry_filters)
        and (not family_filters or family_filters.intersection(provider.families))
    ]
    candidates: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []
    for provider in selected:
        try:
            payload = _request(provider, query.strip(), limit, request_get)
            for index, record in enumerate(_records(provider, payload)):
                family = next(iter(family_filters.intersection(provider.families)), None) if family_filters else None
                candidate = _candidate(provider, record, index, family)
                if candidate:
                    candidates.append(candidate)
        except Exception as exc:
            errors.append({"directory": provider.id, "error": type(exc).__name__})
    return {
        "query": query.strip(),
        "filters": {"families": sorted(family_filters), "registries": sorted(registry_filters)},
        "candidates": candidates[:limit],
        "directories_consulted": [provider.id for provider in selected],
        "errors": errors,
        "directory_metadata": directory_metadata(),
    }

