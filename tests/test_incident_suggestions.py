from app.services.clustering import cluster_items, suggest_incidents


def test_incident_suggestions_are_deterministic_and_explainable():
    items = [
        {"id": "b", "title": "United Nations announced a flood warning", "summary": "river levels continue rising in Dhaka", "source_id": "reliefweb"},
        {"id": "a", "title": "A flood warning followed United Nations", "summary": "river levels continue rising in Dhaka", "source_id": "local-alerts"},
        {"id": "c", "title": "New battery research", "summary": "Solid state cells improve range", "source_id": "science"},
    ]
    clusters = cluster_items(items, similarity_threshold=0.45, min_shared_tokens=3)
    suggestions = suggest_incidents(items, clusters=clusters)

    assert len(suggestions) == 1
    suggestion = suggestions[0]
    assert suggestion.item_ids == ("a", "b")
    assert suggestion.source_ids == ("local-alerts", "reliefweb")
    assert suggestion.title
    assert suggestion.confidence >= 0.45
    assert any("source" in signal for signal in suggestion.signals)
    assert any("United Nations" in entity for entity in suggestion.entities)
    assert suggestion.status == "suggested"


def test_singletons_are_not_incident_suggestions_and_repeated_runs_match():
    items = [{"id": "x", "title": "Unique observation", "summary": "Only one report", "source_id": "one"}]
    first = [suggestion.to_dict() for suggestion in suggest_incidents(items)]
    second = [suggestion.to_dict() for suggestion in suggest_incidents(list(reversed(items)))]
    assert first == second == []
