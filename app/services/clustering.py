"""Deterministic event clustering for normalized item-like mappings.

This module does not call an AI model, search service, database, or network.
It groups observations only when their normalized content hashes match or
their token sets meet an explicit similarity threshold.  Every accepted edge
keeps its method, score, and shared tokens so a caller can explain the cluster.
"""

from __future__ import annotations

import hashlib
import re
import unicodedata
from dataclasses import dataclass
from typing import Any, Mapping, Sequence


TOKEN_RE = re.compile(r"[^\W_]+", re.UNICODE)


def _clean(value: Any) -> str:
    value = unicodedata.normalize("NFKC", str(value or "")).casefold()
    return " ".join(value.split())


def _tokens(value: str) -> frozenset[str]:
    return frozenset(TOKEN_RE.findall(_clean(value)))


def _digest(title: str, summary: str) -> str:
    canonical = f"{_clean(title)}\n{_clean(summary)}"
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class NormalizedItem:
    """Stable comparison representation derived from an item-like mapping."""

    item_id: str
    title: str
    summary: str
    url: str
    content_hash: str
    hash_kind: str
    tokens: frozenset[str]
    source_id: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "item_id": self.item_id,
            "title": self.title,
            "summary": self.summary,
            "url": self.url,
            "content_hash": self.content_hash,
            "hash_kind": self.hash_kind,
            "tokens": sorted(self.tokens),
            "source_id": self.source_id,
        }


@dataclass(frozen=True)
class ClusterLink:
    """One accepted pairwise connection inside a cluster."""

    left_id: str
    right_id: str
    method: str
    score: float
    shared_tokens: tuple[str, ...] = ()
    reason: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "left_id": self.left_id,
            "right_id": self.right_id,
            "method": self.method,
            "score": self.score,
            "shared_tokens": list(self.shared_tokens),
            "reason": self.reason,
        }


@dataclass(frozen=True)
class EventCluster:
    """A deterministic cluster and the evidence that connected its items."""

    cluster_id: str
    item_ids: tuple[str, ...]
    links: tuple[ClusterLink, ...]
    reason: str
    methods: tuple[str, ...]
    similarity_threshold: float

    @property
    def size(self) -> int:
        return len(self.item_ids)

    @property
    def is_singleton(self) -> bool:
        return self.size == 1

    def to_dict(self) -> dict[str, Any]:
        return {
            "cluster_id": self.cluster_id,
            "item_ids": list(self.item_ids),
            "size": self.size,
            "is_singleton": self.is_singleton,
            "links": [link.to_dict() for link in self.links],
            "reason": self.reason,
            "methods": list(self.methods),
            "similarity_threshold": self.similarity_threshold,
        }


def normalize_item(item: Mapping[str, Any], *, index: int = 0) -> NormalizedItem:
    """Normalize a mapping without requiring a specific ORM or schema.

    Accepted aliases are ``id``/``item_id``, ``summary``/``content``/
    ``description``, and ``source_id``/``source``.  Missing content hashes are
    derived from normalized title and summary, never from an AI-generated
    representation.
    """

    title = _clean(item.get("title", ""))
    summary = _clean(item.get("summary") or item.get("content") or item.get("description") or "")
    url = _clean(item.get("url") or item.get("link") or "")
    item_id = _clean(item.get("item_id") or item.get("id") or url or f"item-{index}")
    provided_hash = _clean(item.get("content_hash") or item.get("hash") or "")
    content_hash = provided_hash or _digest(title, summary)
    hash_kind = "provided" if provided_hash else "derived"
    return NormalizedItem(
        item_id=item_id,
        title=title,
        summary=summary,
        url=url,
        content_hash=content_hash,
        hash_kind=hash_kind,
        tokens=_tokens(f"{title} {summary}"),
        source_id=_clean(item.get("source_id") or item.get("source") or "") or None,
    )


# British spelling matches Synoptic's existing ``normalise_topics`` naming.
normalise_item = normalize_item


def token_similarity(left: NormalizedItem | Mapping[str, Any], right: NormalizedItem | Mapping[str, Any]) -> float:
    """Return deterministic Jaccard similarity over normalized title/body tokens."""

    left_item = left if isinstance(left, NormalizedItem) else normalize_item(left)
    right_item = right if isinstance(right, NormalizedItem) else normalize_item(right)
    union = left_item.tokens | right_item.tokens
    if not union:
        return 1.0 if left_item.content_hash == right_item.content_hash else 0.0
    return len(left_item.tokens & right_item.tokens) / len(union)


def _pair_link(
    left: NormalizedItem,
    right: NormalizedItem,
    *,
    similarity_threshold: float,
    min_shared_tokens: int,
) -> ClusterLink | None:
    if left.content_hash == right.content_hash:
        return ClusterLink(
            left.item_id,
            right.item_id,
            "content_hash",
            1.0,
            tuple(sorted(left.tokens & right.tokens)),
            "normalized content hashes are identical",
        )
    shared = left.tokens & right.tokens
    score = token_similarity(left, right)
    if len(shared) < min_shared_tokens or score < similarity_threshold:
        return None
    shared_text = ", ".join(sorted(shared)[:8])
    return ClusterLink(
        left.item_id,
        right.item_id,
        "token_similarity",
        round(score, 6),
        tuple(sorted(shared)),
        f"Jaccard token similarity {score:.3f} >= {similarity_threshold:.3f}; shared tokens: {shared_text}",
    )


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
        if left_root == right_root:
            return
        if left_root < right_root:
            self.parent[right_root] = left_root
        else:
            self.parent[left_root] = right_root


def _cluster_id(item_ids: Sequence[str]) -> str:
    value = "|".join(sorted(item_ids))
    return "cluster-" + hashlib.sha256(value.encode("utf-8")).hexdigest()[:16]


def cluster_items(
    items: Sequence[Mapping[str, Any] | NormalizedItem],
    *,
    similarity_threshold: float = 0.55,
    min_shared_tokens: int = 2,
    include_singletons: bool = True,
) -> list[EventCluster]:
    """Cluster item-like mappings using exact hashes and deterministic tokens.

    Pair links are computed in stable item-ID order and connected components
    are returned in stable cluster-ID order.  Therefore the same inputs yield
    the same clusters regardless of input order, provided item IDs are stable.
    Similarity edges are transitive by design; every edge remains visible in
    ``EventCluster.links`` so the caller can inspect why a component formed.
    """

    if not 0.0 <= similarity_threshold <= 1.0:
        raise ValueError("similarity_threshold must be between 0 and 1")
    if min_shared_tokens < 1:
        raise ValueError("min_shared_tokens must be at least 1")

    normalized = [
        item if isinstance(item, NormalizedItem) else normalize_item(item, index=index)
        for index, item in enumerate(items)
    ]
    by_id: dict[str, NormalizedItem] = {}
    for item in normalized:
        if item.item_id in by_id:
            raise ValueError(f"duplicate item id: {item.item_id}")
        by_id[item.item_id] = item
    ordered = [by_id[item_id] for item_id in sorted(by_id)]
    union_find = _UnionFind([item.item_id for item in ordered])
    links: list[ClusterLink] = []
    for index, left in enumerate(ordered):
        for right in ordered[index + 1:]:
            link = _pair_link(
                left,
                right,
                similarity_threshold=similarity_threshold,
                min_shared_tokens=min_shared_tokens,
            )
            if link is not None:
                links.append(link)
                union_find.union(left.item_id, right.item_id)

    components: dict[str, list[str]] = {}
    for item in ordered:
        components.setdefault(union_find.find(item.item_id), []).append(item.item_id)
    links_by_root: dict[str, list[ClusterLink]] = {}
    for link in links:
        links_by_root.setdefault(union_find.find(link.left_id), []).append(link)

    clusters: list[EventCluster] = []
    for root, item_ids in components.items():
        item_ids = sorted(item_ids)
        component_links = tuple(sorted(links_by_root.get(root, []), key=lambda link: (link.left_id, link.right_id, link.method)))
        if not include_singletons and len(item_ids) == 1:
            continue
        methods = tuple(sorted({link.method for link in component_links}))
        if not component_links:
            reason = "singleton: no content-hash or token-similarity link met the configured threshold"
        elif methods == ("content_hash",):
            reason = "clustered because normalized content hashes match"
        elif methods == ("token_similarity",):
            reason = f"clustered because token similarity met the {similarity_threshold:.3f} threshold"
        else:
            reason = "clustered through exact content-hash and token-similarity links"
        clusters.append(
            EventCluster(
                cluster_id=_cluster_id(item_ids),
                item_ids=tuple(item_ids),
                links=component_links,
                reason=reason,
                methods=methods,
                similarity_threshold=similarity_threshold,
            )
        )
    return sorted(clusters, key=lambda cluster: cluster.cluster_id)

