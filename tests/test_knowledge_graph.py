import json

from app.services.entities import (
    build_knowledge_graph,
    normalize_entities,
    normalize_relationships,
)


def test_entities_merge_only_explicit_aliases_and_keep_provenance():
    entities = normalize_entities(
        [
            {"name": "United Nations", "entity_type": "organisation", "aliases": ["UN"], "confidence": 0.7, "item_id": 4, "source_id": 8},
            {"name": "UN", "entity_type": "organisation", "confidence": 0.9, "item_id": 5, "source_id": 9},
            {"name": "NASA", "entity_type": "organisation", "confidence": 0.8, "item_id": 4},
        ]
    )

    united_nations = next(entity for entity in entities if entity.canonical_name == "UN")
    assert united_nations.canonical_name == "UN"
    assert united_nations.aliases == ("United Nations",)
    assert united_nations.item_ids == ("4", "5")
    assert united_nations.source_ids == ("8", "9")
    assert len(entities) == 2


def test_relationships_resolve_aliases_dedupe_undirected_mentions_and_keep_confidence():
    entities = normalize_entities(
        [
            {"name": "United Nations", "entity_type": "organisation", "aliases": ["UN"]},
            {"name": "NASA", "entity_type": "organisation"},
        ]
    )
    relationships = normalize_relationships(
        [
            {"left": "UN", "right": "NASA", "relation": "co-mentioned", "confidence": 0.5, "item_id": 1},
            {"left": "NASA", "right": "United Nations", "relation": "co-mentioned", "confidence": 0.8, "item_id": 2},
        ],
        entities,
    )

    assert len(relationships) == 1
    assert relationships[0].confidence == 0.8
    assert relationships[0].item_ids == ("1", "2")
    assert relationships[0].mention_count == 2


def test_graph_output_is_serializable_and_unknown_relationships_do_not_create_nodes():
    graph = build_knowledge_graph(
        [{"name": "Alpha Group", "entity_type": "organisation", "aliases": ["AG"]}, {"name": "Paris", "entity_type": "place"}],
        [{"left": "AG", "right": "Paris", "relation": "operates-in", "confidence": 0.6}, {"left": "missing", "right": "Paris"}],
    )
    assert len(graph["entities"]) == 2
    assert graph["relationships"][0]["relation"] == "operates-in"
    assert json.loads(json.dumps(graph)) == graph
