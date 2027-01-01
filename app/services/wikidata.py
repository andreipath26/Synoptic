"""Keyless Wikidata entity enrichment through the public SPARQL endpoint."""

import hashlib
import json
import re
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Callable

import httpx


ENDPOINT = "https://query.wikidata.org/sparql"


@dataclass(frozen=True)
class WikidataEntity:
    qid: str
    uri: str
    label: str
    description: str
    aliases: tuple[str, ...]
    language: str
    query_hash: str
    collected_at: str
    endpoint: str = ENDPOINT

    def to_dict(self) -> dict[str, Any]:
        return {
            "qid": self.qid, "uri": self.uri, "label": self.label,
            "description": self.description, "aliases": list(self.aliases),
            "language": self.language, "query_hash": self.query_hash,
            "collected_at": self.collected_at, "endpoint": self.endpoint,
        }


def _escape(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')


def build_query(term: str, language: str = "en", limit: int = 20) -> str:
    term = term.strip()
    if not term:
        raise ValueError("Wikidata search term must not be empty")
    if len(term) > 200:
        raise ValueError("Wikidata search term is too long")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", language):
        raise ValueError("Wikidata language must be a language code")
    if limit < 1 or limit > 100:
        raise ValueError("Wikidata limit must be between 1 and 100")
    escaped = _escape(term)
    return f'''SELECT ?item ?itemLabel ?itemDescription ?alias WHERE {{
      ?item rdfs:label ?itemLabel . FILTER(LANG(?itemLabel) = "{language}" && CONTAINS(LCASE(?itemLabel), LCASE("{escaped}")))
      OPTIONAL {{ ?item skos:altLabel ?alias . FILTER(LANG(?alias) = "{language}") }}
      SERVICE wikibase:label {{ bd:serviceParam wikibase:language "{language}". }}
    }} LIMIT {limit}'''


def normalize_results(payload: dict[str, Any], *, query: str, language: str = "en", endpoint: str = ENDPOINT) -> list[WikidataEntity]:
    query_hash = hashlib.sha256(query.encode("utf-8")).hexdigest()
    collected_at = datetime.now(timezone.utc).isoformat()
    grouped: dict[str, dict[str, Any]] = {}
    for row in payload.get("results", {}).get("bindings", []):
        uri = str(row.get("item", {}).get("value", ""))
        qid = uri.rsplit("/", 1)[-1]
        if not re.fullmatch(r"Q[0-9]+", qid):
            continue
        current = grouped.setdefault(qid, {"uri": uri, "label": "", "description": "", "aliases": set()})
        current["label"] = current["label"] or str(row.get("itemLabel", {}).get("value", ""))
        current["description"] = current["description"] or str(row.get("itemDescription", {}).get("value", ""))
        alias = str(row.get("alias", {}).get("value", ""))
        if alias:
            current["aliases"].add(alias)
    return [WikidataEntity(qid, value["uri"], value["label"], value["description"], tuple(sorted(value["aliases"])), language, query_hash, collected_at, endpoint) for qid, value in sorted(grouped.items())]


def search(term: str, *, language: str = "en", limit: int = 20, endpoint: str = ENDPOINT, request_get: Callable | None = None) -> list[WikidataEntity]:
    if not endpoint.startswith("https://"):
        raise ValueError("Wikidata endpoint must use HTTPS")
    query = build_query(term, language, limit)
    request_get = request_get or httpx.get
    response = request_get(endpoint, params={"query": query, "format": "json"}, headers={"Accept": "application/sparql-results+json", "User-Agent": "Synoptic/0.1"}, timeout=30.0, follow_redirects=True)
    response.raise_for_status()
    return normalize_results(response.json(), query=query, language=language, endpoint=endpoint)
