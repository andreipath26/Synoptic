from app.services.wikidata import build_query, normalize_results, search


def test_wikidata_normalizes_entities_and_groups_aliases():
    payload = {"results": {"bindings": [
        {"item": {"value": "http://www.wikidata.org/entity/Q42"}, "itemLabel": {"value": "Douglas Adams"}, "itemDescription": {"value": "author"}, "alias": {"value": "Douglas Noel Adams"}},
        {"item": {"value": "http://www.wikidata.org/entity/Q42"}, "itemLabel": {"value": "Douglas Adams"}, "itemDescription": {"value": "author"}, "alias": {"value": "Douglas Adams"}},
    ]}}
    items = normalize_results(payload, query="douglas", language="en")
    assert len(items) == 1
    assert items[0].qid == "Q42"
    assert "Douglas Noel Adams" in items[0].aliases
    assert len(items[0].query_hash) == 64


def test_wikidata_search_uses_public_https_endpoint():
    captured = {}

    class Response:
        def raise_for_status(self): pass
        def json(self): return {"results": {"bindings": []}}

    def get(url, **kwargs):
        captured.update(url=url, kwargs=kwargs)
        return Response()

    assert search("earthquake", request_get=get) == []
    assert captured["url"].startswith("https://")
    assert captured["kwargs"]["params"]["format"] == "json"


def test_wikidata_query_validates_inputs():
    import pytest
    with pytest.raises(ValueError): build_query("", "en")
    with pytest.raises(ValueError): build_query("test", "bad language")
    with pytest.raises(ValueError): search("test", endpoint="http://example.test")
