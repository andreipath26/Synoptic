import json

import pytest

from app.services.clustering import (
    cluster_items,
    normalize_item,
    token_similarity,
)


def test_normalization_accepts_item_like_aliases_and_derives_stable_hash():
    first = normalize_item(
        {"id": "A", "title": "  Flood Warning ", "content": "River level rising", "link": "https://example.test/a"}
    )
    second = normalize_item(
        {"item_id": "A", "title": "flood warning", "summary": "River level rising", "url": "https://example.test/a"}
    )

    assert first.item_id == "a"
    assert first.hash_kind == "derived"
    assert first.content_hash == second.content_hash
    assert first.tokens == frozenset({"flood", "warning", "river", "level", "rising"})


def test_exact_content_hash_clusters_even_when_text_and_urls_differ():
    clusters = cluster_items(
        [
            {"id": "one", "title": "First headline", "summary": "Different excerpt", "content_hash": "same"},
            {"id": "two", "title": "Translated headline", "summary": "Another excerpt", "content_hash": "same"},
        ]
    )

    assert len(clusters) == 1
    assert clusters[0].item_ids == ("one", "two")
    assert clusters[0].methods == ("content_hash",)
    assert "content hashes" in clusters[0].reason
    assert clusters[0].links[0].score == 1.0
    assert clusters[0].links[0].reason == "normalized content hashes are identical"


def test_token_similarity_clusters_related_items_with_transparent_shared_tokens():
    clusters = cluster_items(
        [
            {"id": "a", "title": "Flood warning issued for Dhaka", "summary": "River levels continue rising"},
            {"id": "b", "title": "Dhaka flood warning issued", "summary": "River levels continue rising rapidly"},
            {"id": "c", "title": "New battery research", "summary": "Solid state cells improve range"},
        ],
        similarity_threshold=0.45,
        min_shared_tokens=3,
    )

    grouped = next(cluster for cluster in clusters if set(cluster.item_ids) == {"a", "b"})
    assert grouped.methods == ("token_similarity",)
    assert "token similarity" in grouped.reason
    assert set(grouped.links[0].shared_tokens) >= {"dhaka", "flood", "warning"}
    assert grouped.links[0].score >= 0.45
    assert any(cluster.item_ids == ("c",) for cluster in clusters)


def test_results_are_stable_when_input_order_changes_and_serializable():
    items = [
        {"id": "z", "title": "Storm reaches coast", "summary": "Wind increases"},
        {"id": "a", "title": "Storm reaches coast", "summary": "Wind increases"},
        {"id": "m", "title": "Unrelated item", "summary": "Independent report"},
    ]
    forward = [cluster.to_dict() for cluster in cluster_items(items)]
    reverse = [cluster.to_dict() for cluster in cluster_items(list(reversed(items)))]

    assert forward == reverse
    assert json.loads(json.dumps(forward)) == forward


def test_singletons_can_be_omitted_and_no_ai_or_hidden_reason_is_used():
    clusters = cluster_items(
        [
            {"id": "a", "title": "One unique event", "summary": "Alpha"},
            {"id": "b", "title": "Another unique event", "summary": "Beta"},
        ],
        include_singletons=False,
    )

    assert clusters == []
    assert "ai" not in cluster_items([{ "id": "x", "title": "A", "summary": "B" }])[0].reason.lower()


def test_similarity_and_validation_are_deterministic():
    left = normalize_item({"id": "left", "title": "Earthquake near coast", "summary": "Magnitude four"})
    right = normalize_item({"id": "right", "title": "Earthquake near coast", "summary": "Magnitude five"})
    assert token_similarity(left, right) == token_similarity(right, left)
    assert token_similarity(left, left) == 1.0

    with pytest.raises(ValueError, match="between 0 and 1"):
        cluster_items([], similarity_threshold=1.1)
    with pytest.raises(ValueError, match="at least 1"):
        cluster_items([], min_shared_tokens=0)
    with pytest.raises(ValueError, match="duplicate item id"):
        cluster_items([{"id": "same", "title": "A"}, {"id": "same", "title": "B"}])

