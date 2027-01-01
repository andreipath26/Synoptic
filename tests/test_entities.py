from app.services.entities import extract_entities, relationships_for_item


def test_entity_extraction_is_conservative_and_relationships_keep_item_evidence():
    entities = extract_entities("The United Nations met NASA officials in Geneva.")
    assert [entity["name"] for entity in entities] == ["The United Nations", "NASA"]
    relationships = relationships_for_item(7, "The United Nations met NASA officials in Geneva.")
    assert relationships[0]["item_id"] == 7
    assert relationships[0]["relation"] == "co-mentioned"
