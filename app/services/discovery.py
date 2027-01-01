"""Deterministic source catalog and transparent source discovery.

This module deliberately has no database, network, or FastAPI dependency.  It
is the inspectable discovery layer that can be called by the API, CLI, or a
future scheduler without making the catalog the only discovery mechanism.

Discovery is intentionally conservative: source country is metadata, never a
quality score.  A candidate contains the exact fields and reasons that caused
it to be returned so callers can display or audit the result.
"""

from __future__ import annotations

import json
import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence
from urllib.parse import urlparse


CATALOG_PATH = Path(__file__).with_name("source_catalog.json")
CATALOG_VERSION = "2027-01-01"
GLOBAL_VALUES = {"global", "world", "worldwide", "all", "all countries", "*"}
LANGUAGE_ALIASES = {
    "arabic": "ar",
    "chinese": "zh",
    "english": "en",
    "french": "fr",
    "german": "de",
    "japanese": "ja",
    "portuguese": "pt",
    "russian": "ru",
    "spanish": "es",
    "turkish": "tr",
}


def _normalise(value: str | None) -> str:
    return " ".join((value or "").casefold().strip().split())


def _tokens(value: str) -> set[str]:
    return {token for token in re.findall(r"[\w]+", _normalise(value)) if len(token) > 1}


def _canonical_language(value: str) -> str:
    normalised = _normalise(value)
    return LANGUAGE_ALIASES.get(normalised, normalised)


def _tuple(values: Iterable[str] | None) -> tuple[str, ...]:
    return tuple(sorted({_normalise(value) for value in (values or ()) if _normalise(value)}))


def _valid_url(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


@dataclass(frozen=True)
class CatalogSource:
    """One inspectable source definition from the replaceable seed catalog."""

    id: str
    name: str
    url: str
    kind: str = "rss"
    modality: str = "text"
    publisher_country: str | None = None
    coverage_countries: tuple[str, ...] = ()
    coverage_regions: tuple[str, ...] = ()
    languages: tuple[str, ...] = ()
    source_category: str = "unknown"
    source_family: str = "other"
    data_role: str = "observation"
    access_mode: str = "public"
    primary_source: bool = False
    public_access: bool = True
    requires_api_key: bool = False
    description: str = ""
    tags: tuple[str, ...] = ()
    discovery_queries: tuple[str, ...] = ()

    @classmethod
    def from_record(cls, record: Mapping[str, Any]) -> "CatalogSource":
        required = ("id", "name", "url")
        missing = [key for key in required if not str(record.get(key, "")).strip()]
        if missing:
            raise ValueError(f"Catalog source is missing required fields: {', '.join(missing)}")
        if not _valid_url(str(record["url"])):
            raise ValueError(f"Catalog source has an invalid URL: {record['url']!r}")
        return cls(
            id=str(record["id"]).strip(),
            name=str(record["name"]).strip(),
            url=str(record["url"]).strip(),
            kind=_normalise(str(record.get("kind", "rss"))),
            modality=_normalise(str(record.get("modality", "text"))),
            publisher_country=(str(record["publisher_country"]).strip() or None)
            if record.get("publisher_country") is not None
            else None,
            coverage_countries=_tuple(record.get("coverage_countries")),
            coverage_regions=_tuple(record.get("coverage_regions")),
            languages=_tuple(record.get("languages")),
            source_category=_normalise(str(record.get("source_category", "unknown"))),
            source_family=_normalise(str(record.get("source_family", record.get("source_category", "other")))),
            data_role=_normalise(str(record.get("data_role", "observation"))),
            access_mode=_normalise(str(record.get("access_mode", "public"))),
            primary_source=bool(record.get("primary_source", False)),
            public_access=bool(record.get("public_access", True)),
            requires_api_key=bool(record.get("requires_api_key", False)),
            description=str(record.get("description", "")).strip(),
            tags=_tuple(record.get("tags")),
            discovery_queries=_tuple(record.get("discovery_queries")),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class DiscoveryCandidate:
    """A source plus the evidence explaining why discovery returned it."""

    source: CatalogSource
    score: float
    score_breakdown: dict[str, float] = field(default_factory=dict)
    matched_fields: tuple[str, ...] = ()
    reasons: tuple[str, ...] = ()
    discovery_queries: tuple[str, ...] = ()
    automatic_add: bool = False
    requires_review: bool = True

    def to_dict(self) -> dict[str, Any]:
        return {
            "source": self.source.to_dict(),
            "score": self.score,
            "score_breakdown": dict(self.score_breakdown),
            "matched_fields": list(self.matched_fields),
            "reasons": list(self.reasons),
            "discovery_queries": list(self.discovery_queries),
            "automatic_add": self.automatic_add,
            "requires_review": self.requires_review,
        }


@dataclass(frozen=True)
class DiscoveryResult:
    """Serializable discovery response suitable for a REST/CLI boundary."""

    catalog_version: str
    query: str
    filters: dict[str, list[str]]
    selection_policy: dict[str, Any]
    candidates: tuple[DiscoveryCandidate, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "catalog_version": self.catalog_version,
            "query": self.query,
            "filters": self.filters,
            "selection_policy": self.selection_policy,
            "candidates": [candidate.to_dict() for candidate in self.candidates],
        }


class SourceCatalog:
    """In-memory catalog with deterministic search and replaceable data."""

    def __init__(self, sources: Sequence[CatalogSource], *, version: str = CATALOG_VERSION, origin: str = "builtin") -> None:
        by_id: dict[str, CatalogSource] = {}
        for source in sources:
            if source.id in by_id:
                raise ValueError(f"Duplicate catalog source id: {source.id}")
            by_id[source.id] = source
        self._sources = by_id
        self.version = version
        self.origin = origin

    @classmethod
    def from_records(
        cls,
        records: Sequence[Mapping[str, Any]],
        *,
        version: str = CATALOG_VERSION,
        origin: str = "records",
    ) -> "SourceCatalog":
        return cls([CatalogSource.from_record(record) for record in records], version=version, origin=origin)

    @classmethod
    def load(cls, path: str | Path = CATALOG_PATH) -> "SourceCatalog":
        catalog_path = Path(path)
        payload = json.loads(catalog_path.read_text(encoding="utf-8"))
        if not isinstance(payload, dict) or not isinstance(payload.get("sources"), list):
            raise ValueError("Source catalog must contain a 'sources' list")
        return cls.from_records(
            payload["sources"],
            version=str(payload.get("version", CATALOG_VERSION)),
            origin=str(catalog_path),
        )

    def all(self) -> tuple[CatalogSource, ...]:
        return tuple(self._sources[key] for key in sorted(self._sources))

    def get(self, source_id: str) -> CatalogSource | None:
        return self._sources.get(source_id)

    def metadata(self) -> dict[str, Any]:
        sources = self.all()
        return {
            "catalog_version": self.version,
            "origin": self.origin,
            "source_count": len(sources),
            "countries": sorted({source.publisher_country for source in sources if source.publisher_country}),
            "coverage_regions": sorted({region for source in sources for region in source.coverage_regions}),
            "languages": sorted({language for source in sources for language in source.languages}),
            "modalities": sorted({source.modality for source in sources}),
            "source_categories": sorted({source.source_category for source in sources}),
            "source_families": sorted({source.source_family for source in sources}),
            "data_roles": sorted({source.data_role for source in sources}),
            "access_modes": sorted({source.access_mode for source in sources}),
            "free_public_sources": sum(source.public_access and not source.requires_api_key for source in sources),
        }

    def discover(
        self,
        query: str = "",
        *,
        countries: Iterable[str] = (),
        languages: Iterable[str] = (),
        regions: Iterable[str] = (),
        kinds: Iterable[str] = (),
        modalities: Iterable[str] = (),
        families: Iterable[str] = (),
        roles: Iterable[str] = (),
        limit: int = 20,
    ) -> DiscoveryResult:
        if limit < 1:
            raise ValueError("limit must be at least 1")
        query_text = _normalise(query)
        query_tokens = _tokens(query_text)
        country_filters = {_normalise(value) for value in countries if _normalise(value)}
        requested_languages = {_normalise(value) for value in languages if _normalise(value)}
        language_filters = {_canonical_language(value) for value in requested_languages}
        region_filters = {_normalise(value) for value in regions if _normalise(value)}
        kind_filters = {_normalise(value) for value in kinds if _normalise(value)}
        modality_filters = {_normalise(value) for value in modalities if _normalise(value)}
        family_filters = {_normalise(value) for value in families if _normalise(value)}
        role_filters = {_normalise(value) for value in roles if _normalise(value)}

        ranked: list[DiscoveryCandidate] = []
        for source in self.all():
            if kind_filters and source.kind not in kind_filters:
                continue
            if modality_filters and source.modality not in modality_filters:
                continue
            if family_filters and source.source_family not in family_filters:
                continue
            if role_filters and source.data_role not in role_filters:
                continue
            country_match = self._matches_filter(country_filters, source.coverage_countries)
            language_match = self._matches_filter(language_filters, source.languages)
            region_match = self._matches_filter(region_filters, source.coverage_regions)
            if country_filters and not country_match:
                continue
            if language_filters and not language_match:
                continue
            if region_filters and not region_match:
                continue

            searchable = {
                "name": _tokens(source.name),
                "description": _tokens(source.description),
                "tags": _tokens(" ".join(source.tags)),
                "discovery_queries": _tokens(" ".join(source.discovery_queries)),
                "category": _tokens(source.source_category),
                "countries": _tokens(" ".join(source.coverage_countries)),
                "regions": _tokens(" ".join(source.coverage_regions)),
                "languages": _tokens(" ".join(source.languages)),
                "source_family": _tokens(source.source_family),
                "data_role": _tokens(source.data_role),
            }
            matched_fields: list[str] = []
            reasons: list[str] = []
            breakdown: dict[str, float] = {}
            if query_tokens:
                for field_name, field_tokens in searchable.items():
                    overlap = query_tokens & field_tokens
                    if overlap:
                        matched_fields.append(field_name)
                if matched_fields:
                    breakdown["query_match"] = float(len(set(matched_fields)))
                    reasons.append(f"query terms matched: {', '.join(sorted(set(matched_fields)))}")
                else:
                    continue
            if country_match:
                breakdown["country_or_global_coverage"] = 4.0
                reasons.append("covers the requested country or has global coverage")
            if language_match:
                breakdown["language_match"] = 3.0
                reasons.append("publishes in a requested language")
            if region_match:
                breakdown["region_match"] = 2.0
                reasons.append("covers the requested region")
            if source.public_access and not source.requires_api_key:
                breakdown["free_access"] = 1.0
                reasons.append("public source with no catalog API-key requirement")
            if not query_tokens and not (country_match or language_match or region_match):
                breakdown["catalog_baseline"] = 1.0
                reasons.append("included in the inspectable global catalog baseline")

            ranked.append(
                DiscoveryCandidate(
                    source=source,
                    score=round(sum(breakdown.values()), 3),
                    score_breakdown=breakdown,
                    matched_fields=tuple(sorted(set(matched_fields))),
                    reasons=tuple(reasons),
                    discovery_queries=source.discovery_queries,
                    automatic_add=False,
                    requires_review=True,
                )
            )

        ranked.sort(key=lambda candidate: (-candidate.score, candidate.source.id))
        selected = tuple(ranked[:limit])
        return DiscoveryResult(
            catalog_version=self.version,
            query=query_text,
            filters={
                "countries": sorted(country_filters),
                "languages": sorted(requested_languages),
                "regions": sorted(region_filters),
                "kinds": sorted(kind_filters),
                "modalities": sorted(modality_filters),
                "families": sorted(family_filters),
                "roles": sorted(role_filters),
            },
            selection_policy={
                "ranking": "deterministic score, then stable source id",
                "publisher_country_is_not_a_quality_score": True,
                "global_coverage_matches_country_filters": True,
                "automatic_add": False,
                "requires_review_by_default": True,
            },
            candidates=selected,
        )

    @staticmethod
    def _matches_filter(filters: set[str], values: Sequence[str]) -> bool:
        if not filters:
            return False
        value_set = {_normalise(value) for value in values}
        return bool(value_set & filters) or bool(value_set & GLOBAL_VALUES)


def load_catalog(path: str | Path = CATALOG_PATH) -> SourceCatalog:
    """Load the replaceable catalog used by the default discovery service."""

    return SourceCatalog.load(path)


def catalog_metadata(path: str | Path = CATALOG_PATH) -> dict[str, Any]:
    return load_catalog(path).metadata()


def discover_sources(
    query: str = "",
    *,
    countries: Iterable[str] = (),
    languages: Iterable[str] = (),
    regions: Iterable[str] = (),
    kinds: Iterable[str] = (),
    modalities: Iterable[str] = (),
    families: Iterable[str] = (),
    roles: Iterable[str] = (),
    limit: int = 20,
    catalog: SourceCatalog | None = None,
) -> DiscoveryResult:
    """Return transparent candidates from the configured or supplied catalog."""

    return (catalog or load_catalog()).discover(
        query,
        countries=countries,
        languages=languages,
        regions=regions,
        kinds=kinds,
        modalities=modalities,
        families=families,
        roles=roles,
        limit=limit,
    )

