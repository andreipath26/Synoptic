import json

import pytest

from app.services.discovery import SourceCatalog, catalog_metadata, discover_sources, load_catalog


def test_seed_catalog_is_inspectable_and_global() -> None:
    catalog = load_catalog()
    metadata = catalog.metadata()

    assert metadata["catalog_version"] == "2027-01-01"
    assert metadata["source_count"] >= 15
    assert "global" in metadata["coverage_regions"] or "world" in metadata["coverage_regions"]
    assert {"en", "ar", "fr", "es"}.issubset(set(metadata["languages"]))
    assert len(metadata["countries"]) >= 8


def test_catalog_metadata_is_json_serializable() -> None:
    payload = catalog_metadata()
    assert json.loads(json.dumps(payload)) == payload
    assert payload["free_public_sources"] == payload["source_count"] - 1


def test_discovery_returns_transparent_reasons_and_stable_order() -> None:
    first = discover_sources("earthquake", limit=10).to_dict()
    second = discover_sources("earthquake", limit=10).to_dict()

    assert first == second
    assert first["selection_policy"]["publisher_country_is_not_a_quality_score"] is True
    assert first["candidates"]
    candidate = first["candidates"][0]
    assert candidate["source"]["id"] == "usgs-earthquakes"
    assert candidate["score_breakdown"]["query_match"] >= 1
    assert candidate["reasons"]
    assert candidate["discovery_queries"]
    assert candidate["automatic_add"] is False
    assert candidate["requires_review"] is True


def test_global_sources_are_available_for_a_country_without_local_seed() -> None:
    result = discover_sources("earthquake", countries=["Nepal"], limit=20).to_dict()

    assert result["filters"]["countries"] == ["nepal"]
    assert result["candidates"]
    assert any("global" in candidate["source"]["coverage_countries"] for candidate in result["candidates"])
    assert all("country_or_global_coverage" in candidate["score_breakdown"] for candidate in result["candidates"])


def test_language_and_region_filters_are_explicit() -> None:
    result = discover_sources(
        "news",
        languages=["Arabic"],
        regions=["Middle East"],
        limit=20,
    ).to_dict()

    assert result["filters"]["languages"] == ["arabic"]
    assert result["filters"]["regions"] == ["middle east"]
    assert result["candidates"]
    assert all("ar" in candidate["source"]["languages"] for candidate in result["candidates"])
    assert all(
        "middle east" in candidate["source"]["coverage_regions"]
        or "world" in candidate["source"]["coverage_regions"]
        for candidate in result["candidates"]
    )


def test_source_family_and_data_role_filters_are_explicit() -> None:
    result = discover_sources(families=["research"], roles=["dataset"], limit=20).to_dict()

    assert result["filters"]["families"] == ["research"]
    assert result["filters"]["roles"] == ["dataset"]
    assert result["candidates"]
    assert all(candidate["source"]["source_family"] == "research" for candidate in result["candidates"])
    assert all(candidate["source"]["data_role"] == "dataset" for candidate in result["candidates"])


def test_catalog_can_be_replaced_without_changing_discovery_code(tmp_path) -> None:
    catalog_path = tmp_path / "catalog.json"
    catalog_path.write_text(
        json.dumps(
            {
                "version": "test-1",
                "sources": [
                    {
                        "id": "local-example",
                        "name": "Local Example",
                        "url": "https://example.test/feed.xml",
                        "languages": ["xx"],
                        "coverage_countries": ["Testland"],
                        "coverage_regions": ["test region"],
                        "tags": ["research"],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )

    catalog = SourceCatalog.load(catalog_path)
    result = catalog.discover("research", countries=["Testland"]).to_dict()

    assert result["catalog_version"] == "test-1"
    assert result["candidates"][0]["source"]["id"] == "local-example"
    assert result["candidates"][0]["source"]["publisher_country"] is None


def test_invalid_catalog_records_fail_loudly() -> None:
    with pytest.raises(ValueError, match="invalid URL"):
        SourceCatalog.from_records(
            [{"id": "bad", "name": "Bad", "url": "not-a-url"}]
        )

    with pytest.raises(ValueError, match="Duplicate"):
        SourceCatalog.from_records(
            [
                {"id": "same", "name": "One", "url": "https://one.example"},
                {"id": "same", "name": "Two", "url": "https://two.example"},
            ]
        )

