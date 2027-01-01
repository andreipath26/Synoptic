"""Conservative deterministic entity extraction and graph normalization.

The original extraction helpers intentionally remain small and backwards
compatible.  The normalization layer below turns their loose dictionaries
into stable graph records without asking a model to decide whether two names
are the same entity.  Callers may provide aliases explicitly; only those
aliases and exact normalized spellings are merged.
"""

from __future__ import annotations

import hashlib
import re
import unicodedata
from dataclasses import dataclass
from itertools import combinations
from typing import Any, Mapping, Sequence


ENTITY_PATTERN = re.compile(r"\b(?:[A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,3}|[A-Z]{2,}[A-Z0-9-]*)\b")


def extract_entities(text: str) -> list[dict]:
    found = []
    seen = set()
    for match in ENTITY_PATTERN.finditer(text or ""):
        value = " ".join(match.group(0).split())
        key = value.casefold()
        if key in seen or len(value) < 3:
            continue
        seen.add(key)
        found.append({"name": value, "entity_type": "possible_named_entity", "start": match.start(), "end": match.end(), "confidence": 0.5})
    return found


def relationships_for_item(item_id: int, text: str) -> list[dict]:
    entities = extract_entities(text)
    return [
        {"item_id": item_id, "left": left["name"], "right": right["name"], "relation": "co-mentioned", "confidence": 0.5}
        for left, right in combinations(entities, 2)
    ]


def normalize_entity_key(value: Any) -> str:
    """Return the conservative key used for exact entity/alias matching."""

    value = unicodedata.normalize("NFKC", str(value or "")).casefold()
    value = re.sub(r"[^\w\s.-]+", " ", value, flags=re.UNICODE)
    return " ".join(value.split()).strip(" .-")


def _display_name(value: Any) -> str:
    return " ".join(unicodedata.normalize("NFKC", str(value or "")).split()).strip()


def _confidence(value: Any, default: float = 0.5) -> float:
    try:
        return max(0.0, min(1.0, float(value)))
    except (TypeError, ValueError):
        return default


@dataclass(frozen=True)
class NormalizedEntity:
    """A stable entity record assembled from exact names and explicit aliases."""

    entity_id: str
    canonical_name: str
    entity_type: str
    aliases: tuple[str, ...]
    confidence: float
    mention_count: int = 0
    item_ids: tuple[str, ...] = ()
    source_ids: tuple[str, ...] = ()

    @property
    def name(self) -> str:
        """Compatibility alias for the database/UI field name."""

        return self.canonical_name

    def to_dict(self) -> dict[str, Any]:
        return {
            "entity_id": self.entity_id,
            "name": self.canonical_name,
            "canonical_name": self.canonical_name,
            "entity_type": self.entity_type,
            "aliases": list(self.aliases),
            "confidence": self.confidence,
            "mention_count": self.mention_count,
            "item_ids": list(self.item_ids),
            "source_ids": list(self.source_ids),
        }


@dataclass(frozen=True)
class NormalizedRelationship:
    """A deduplicated relationship with traceable observation identifiers."""

    left_entity_id: str
    right_entity_id: str
    relation: str
    confidence: float
    item_ids: tuple[str, ...] = ()
    mention_count: int = 1

    def to_dict(self) -> dict[str, Any]:
        return {
            "left_entity_id": self.left_entity_id,
            "right_entity_id": self.right_entity_id,
            "relation": self.relation,
            "confidence": self.confidence,
            "item_ids": list(self.item_ids),
            "mention_count": self.mention_count,
        }


class _UnionFind:
    def __init__(self, values: Sequence[str]) -> None:
        self.parent = {value: value for value in values}

    def find(self, value: str) -> str:
        parent = self.parent[value]
        if parent != value:
            self.parent[value] = self.find(parent)
        return self.parent[value]

    def union(self, left: str, right: str) -> None:
        left_root, right_root = self.find(left), self.find(right)
        if left_root != right_root:
            self.parent[max(left_root, right_root)] = min(left_root, right_root)


def _entity_id(entity_type: str, keys: Sequence[str]) -> str:
    material = f"{normalize_entity_key(entity_type)}|{'|'.join(sorted(set(keys)))}"
    return "entity-" + hashlib.sha256(material.encode("utf-8")).hexdigest()[:16]


def normalize_entities(candidates: Sequence[Mapping[str, Any]]) -> list[NormalizedEntity]:
    """Merge exact spellings and explicitly supplied aliases deterministically.

    No fuzzy matching is performed.  A candidate can contain ``name`` or
    ``canonical_name``, an optional ``aliases`` sequence, ``entity_type``,
    ``confidence``, and optional ``item_id``/``source_id`` provenance fields.
    """

    prepared: list[dict[str, Any]] = []
    keys: set[str] = set()
    for candidate in candidates:
        name = _display_name(candidate.get("canonical_name") or candidate.get("name"))
        if not name:
            continue
        entity_type = _display_name(candidate.get("entity_type") or "possible_named_entity") or "possible_named_entity"
        aliases = candidate.get("aliases", ()) or ()
        if isinstance(aliases, str):
            aliases = (aliases,)
        values = [name, *(_display_name(alias) for alias in aliases)]
        entity_keys = {normalize_entity_key(value) for value in values if normalize_entity_key(value)}
        if not entity_keys:
            continue
        keys.update(entity_keys)
        prepared.append({
            "name": name,
            "type": entity_type,
            "keys": entity_keys,
            "values": tuple(value for value in values if value),
            "confidence": _confidence(candidate.get("confidence")),
            "item_id": str(candidate.get("item_id")) if candidate.get("item_id") is not None else None,
            "source_id": str(candidate.get("source_id")) if candidate.get("source_id") is not None else None,
        })

    union_find = _UnionFind(sorted(keys))
    for candidate in prepared:
        values = sorted(candidate["keys"])
        for key in values[1:]:
            union_find.union(values[0], key)

    groups: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for candidate in prepared:
        roots = {union_find.find(key) for key in candidate["keys"]}
        root = min(roots)
        groups.setdefault((candidate["type"], root), []).append(candidate)

    normalized: list[NormalizedEntity] = []
    for (entity_type, _root), members in groups.items():
        all_keys = sorted({key for member in members for key in member["keys"]})
        best = sorted(members, key=lambda member: (-member["confidence"], -len(member["name"]), normalize_entity_key(member["name"])))[0]
        canonical = best["name"]
        canonical_key = normalize_entity_key(canonical)
        aliases = sorted({value for member in members for value in member["values"] if normalize_entity_key(value) != canonical_key}, key=normalize_entity_key)
        item_ids = tuple(sorted({member["item_id"] for member in members if member["item_id"]}))
        source_ids = tuple(sorted({member["source_id"] for member in members if member["source_id"]}))
        normalized.append(
            NormalizedEntity(
                entity_id=_entity_id(entity_type, all_keys),
                canonical_name=canonical,
                entity_type=entity_type,
                aliases=tuple(aliases),
                confidence=round(max(member["confidence"] for member in members), 6),
                mention_count=len(members),
                item_ids=item_ids,
                source_ids=source_ids,
            )
        )
    return sorted(normalized, key=lambda entity: entity.entity_id)


def _entity_lookup(entities: Sequence[NormalizedEntity]) -> dict[str, NormalizedEntity]:
    lookup: dict[str, NormalizedEntity] = {}
    for entity in entities:
        lookup[entity.entity_id] = entity
        lookup[normalize_entity_key(entity.canonical_name)] = entity
        for alias in entity.aliases:
            lookup[normalize_entity_key(alias)] = entity
    return lookup


def normalize_relationships(
    relationships: Sequence[Mapping[str, Any]],
    entities: Sequence[NormalizedEntity],
) -> list[NormalizedRelationship]:
    """Resolve relationship endpoints through entity IDs/names/aliases.

    ``co-mentioned`` is treated as undirected and its endpoints are sorted.
    Other relations preserve direction.  Duplicate observations are merged by
    endpoint and relation, retaining the highest confidence and all item IDs.
    Unknown endpoints are ignored rather than creating orphan graph nodes.
    """

    lookup = _entity_lookup(entities)
    merged: dict[tuple[str, str, str], dict[str, Any]] = {}
    for relationship in relationships:
        relation = _display_name(relationship.get("relation") or "related-to") or "related-to"
        left_value = relationship.get("left_entity_id") or relationship.get("left") or relationship.get("source")
        right_value = relationship.get("right_entity_id") or relationship.get("right") or relationship.get("target")
        left = lookup.get(str(left_value)) or lookup.get(normalize_entity_key(left_value))
        right = lookup.get(str(right_value)) or lookup.get(normalize_entity_key(right_value))
        if left is None or right is None or left.entity_id == right.entity_id:
            continue
        left_id, right_id = left.entity_id, right.entity_id
        if relation.casefold() == "co-mentioned" and right_id < left_id:
            left_id, right_id = right_id, left_id
        key = (left_id, right_id, normalize_entity_key(relation))
        record = merged.setdefault(key, {"confidence": 0.0, "item_ids": set(), "mentions": 0})
        record["confidence"] = max(record["confidence"], _confidence(relationship.get("confidence")))
        item_id = relationship.get("item_id")
        if item_id is not None:
            record["item_ids"].add(str(item_id))
        record["mentions"] += 1
    return [
        NormalizedRelationship(left, right, relation, round(value["confidence"], 6), tuple(sorted(value["item_ids"])), value["mentions"])
        for (left, right, relation), value in sorted(merged.items())
    ]


def build_knowledge_graph(
    entity_candidates: Sequence[Mapping[str, Any]],
    relationship_candidates: Sequence[Mapping[str, Any]] = (),
) -> dict[str, list[dict[str, Any]]]:
    """Build serializable normalized graph records in one deterministic pass."""

    entities = normalize_entities(entity_candidates)
    relationships = normalize_relationships(relationship_candidates, entities)
    return {
        "entities": [entity.to_dict() for entity in entities],
        "relationships": [relationship.to_dict() for relationship in relationships],
    }
