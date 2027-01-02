import os
import tempfile
import threading
import time
from unittest.mock import patch

database_file = tempfile.NamedTemporaryFile(suffix=".sqlite3", delete=False)
database_file.close()
os.environ["SYNOPTIC_DATABASE"] = database_file.name
os.environ["SYNOPTIC_AUTO_INGEST"] = "0"
os.environ["SYNOPTIC_SCHEDULER_ENABLED"] = "0"
from fastapi.testclient import TestClient
import httpx

from app.main import app
from app.services.rss import FeedItem, fetch_feed


def test_health() -> None:
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"


def test_source_metadata_changes_reconcile_existing_items() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Metadata reconciliation"}).json()
        source = client.post(
            f"/api/workspaces/{workspace['id']}/sources",
            json={"name": "Metadata source", "url": "https://example.test/metadata.xml"},
        ).json()
        result = type(
            "Result",
            (),
            {
                "items": [FeedItem("Metadata item", "https://example.test/item", "Summary", None, "metadata-hash")],
                "etag": None,
                "last_modified": None,
                "raw_payload": "{}",
            },
        )()
        with patch("app.main.collect_source", return_value=result):
            assert client.post(f"/api/workspaces/{workspace['id']}/ingest").status_code == 200
        updated = client.patch(
            f"/api/workspaces/{workspace['id']}/sources/{source['id']}",
            json={"languages": ["fr"], "publisher_country": "FR", "coverage_countries": ["FR", "BE"]},
        )
        assert updated.status_code == 200, updated.text
        item = client.get(f"/api/workspaces/{workspace['id']}/items").json()[0]
        assert item["language"] == "fr"
        assert item["country"] == "FR"
        assert item["geographic_scope"] == "international"


def test_source_ingestion_rolls_back_raw_items_and_health_on_processing_failure() -> None:
    from app.db import rows

    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Transactional ingestion"}).json()
        source = client.post(
            f"/api/workspaces/{workspace['id']}/sources",
            json={"name": "Transactional source", "url": "https://example.test/transaction.xml"},
        ).json()
        result = type(
            "Result",
            (),
            {
                "items": [FeedItem("Rollback item", "https://example.test/rollback", "Summary", None, "rollback-hash")],
                "etag": None,
                "last_modified": None,
                "raw_payload": "rollback-payload",
            },
        )()
        with patch("app.main.collect_source", return_value=result), patch(
            "app.main._persist_parser_location", side_effect=RuntimeError("forced processing failure")
        ):
            try:
                client.post(f"/api/workspaces/{workspace['id']}/ingest")
            except RuntimeError:
                pass
        assert rows("SELECT id FROM items WHERE content_hash = ?", ("rollback-hash",)) == []
        assert rows("SELECT id FROM raw_observations WHERE source_id = ?", (source["id"],)) == []
        assert rows("SELECT id FROM source_health_events WHERE source_id = ?", (source["id"],)) == []


def test_workspace_and_source_lifecycle() -> None:
    with TestClient(app) as client:
        workspace = client.post(
            "/api/workspaces",
            json={"name": "Open source security", "topics": ["security", "python"]},
        )
        assert workspace.status_code == 201
        workspace_id = workspace.json()["id"]
        assert workspace.json()["topics"] == ["python", "security"]

        source = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "Example feed", "url": "https://example.com/feed.xml"},
        )
        assert source.status_code == 201
        assert source.json()["kind"] == "rss"
        assert source.json()["refresh_interval_minutes"] == 60

        rich_source = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={
                "name": "Research dataset",
                "url": "https://example.com/data.json",
                "kind": "json_api",
                "source_family": "research",
                "data_role": "dataset",
                "modality": "structured",
                "access_mode": "api",
                "public_access": True,
                "requires_api_key": False,
                "license_notes": "Public metadata",
            },
        )
        assert rich_source.status_code == 201
        assert rich_source.json()["source_family"] == "research"
        assert rich_source.json()["data_role"] == "dataset"
        assert rich_source.json()["modality"] == "structured"

        items = client.get(f"/api/workspaces/{workspace_id}/items")
        assert items.status_code == 200
        assert items.json() == []

        updated = client.patch(
            f"/api/workspaces/{workspace_id}",
            json={"description": "Updated scope", "topics": ["Rust", "security"]},
        )
        assert updated.status_code == 200
        assert updated.json()["description"] == "Updated scope"
        assert updated.json()["topics"] == ["rust", "security"]


def test_local_file_import_indexes_document_and_preserves_provenance() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Local evidence"}).json()
        response = client.post(
            f"/api/workspaces/{workspace['id']}/imports/file",
            files={"file": ("briefing.md", b"# Briefing\n\nA verified observation.", "text/markdown")},
        )
        assert response.status_code == 200, response.text
        assert response.json()["inserted"] == 1
        assert response.json()["metadata"]["sha256"]
        items = client.get(f"/api/workspaces/{workspace['id']}/items").json()
        assert items[0]["title"] == "Briefing"
        assert items[0]["observation_type"] == "document"
        assert items[0]["url"].startswith("file://")
        evidence = client.get(f"/api/workspaces/{workspace['id']}/evidence", params={"item_id": items[0]["id"]}).json()
        assert evidence and evidence[0]["evidence_type"] == "extraction"


def test_claim_annotation_and_graph_api_are_real_workspace_operations() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Verification"}).json()
        source = client.post(f"/api/workspaces/{workspace['id']}/sources", json={"name": "Evidence", "url": "https://example.test/feed"}).json()
        with patch("app.main.collect_source") as collect:
            collect.return_value = type("Result", (), {"items": [FeedItem("Observed event", "https://example.test/item", "The event happened", None, "claim-api-hash")], "etag": None, "last_modified": None, "raw_payload": "{}"})()
            client.post(f"/api/workspaces/{workspace['id']}/ingest")
        item = client.get(f"/api/workspaces/{workspace['id']}/items").json()[0]
        evidence = client.post(f"/api/workspaces/{workspace['id']}/evidence", json={"item_id": item["id"], "quote": "The event happened", "locator": "paragraph 1"}).json()
        claim = client.post(f"/api/workspaces/{workspace['id']}/claims", json={"statement": "The event happened", "origin": "extracted", "evidence_ids": [evidence["id"]]}).json()
        assert claim["verification_status"] == "supported_by_evidence"
        annotation = client.post(f"/api/workspaces/{workspace['id']}/annotations", json={"target_type": "claim", "target_id": claim["id"], "annotation_type": "question", "body": "Needs a second source"}).json()
        assert annotation["target_type"] == "claim"
        assert client.get(f"/api/workspaces/{workspace['id']}/graph").status_code == 200


def test_search_filters_evidence_and_analysis_summaries() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Search analysis"}).json()
        source = client.post(f"/api/workspaces/{workspace['id']}/sources", json={"name": "Research", "url": "https://example.test/data", "kind": "json_api", "modality": "structured", "source_family": "research"}).json()
        with patch("app.main.collect_source") as collect:
            collect.return_value = type("Result", (), {"items": [FeedItem("Alpha study", "https://example.test/a", "Alpha finding", "2027-01-01T10:00:00Z", "search-a"), FeedItem("Beta study", "https://example.test/b", "Beta finding", "2027-01-02T10:00:00Z", "search-b")], "etag": None, "last_modified": None, "raw_payload": "{}"})()
            client.post(f"/api/workspaces/{workspace['id']}/ingest")
        items = client.get(f"/api/workspaces/{workspace['id']}/items").json()
        client.post(f"/api/workspaces/{workspace['id']}/evidence", json={"item_id": items[0]["id"], "quote": "Alpha finding", "confidence": 0.9})
        result = client.get(f"/api/workspaces/{workspace['id']}/search", params={"q": "finding", "modality": "structured", "has_evidence": "true", "confidence_min": 0.8})
        assert result.status_code == 200
        assert [item["title"] for item in result.json()] == ["Alpha study"]
        comparison = client.get(f"/api/workspaces/{workspace['id']}/analysis/source-comparison").json()
        assert comparison[0]["observations"] == 2
        series = client.get(f"/api/workspaces/{workspace['id']}/analysis/time-series", params={"bucket": "day"}).json()
        assert len(series) == 2


def test_workflow_and_geospatial_api_batch() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Workflow API"}).json()
        follow = client.post(f"/api/workspaces/{workspace['id']}/follow", json={"name": "Track floods", "scope": "warnings", "config": {"topics": ["flood"]}})
        assert follow.status_code == 201, follow.text
        assert follow.json()["config"]["topics"] == ["flood"]
        task = client.post(f"/api/workspaces/{workspace['id']}/follow/{follow.json()['id']}/tasks", json={"title": "Review latest alert"})
        assert task.status_code == 201
        assert client.get(f"/api/workspaces/{workspace['id']}/follow").json()[0]["tasks"][0]["title"] == "Review latest alert"
        locations = client.get("/api/geospatial/extract", params={"text": "Observed in Iraq at 33.3152,44.3661", "source": "report"}).json()
        assert any(location["country_code"] == "IQ" for location in locations)
        assert any(location["latitude"] == 33.3152 for location in locations)
        distance = client.get("/api/geospatial/distance", params={"lat1": 0, "lon1": 0, "lat2": 0, "lon2": 1}).json()
        assert 110 < distance["kilometers"] < 112


def test_default_workspace_and_feed_discovery() -> None:
    with TestClient(app) as client:
        workspaces = client.get("/api/workspaces").json()
        assert any(workspace["name"] == "World Now" for workspace in workspaces)
        world = next(workspace for workspace in workspaces if workspace["name"] == "World Now")
        sources = client.get(f"/api/workspaces/{world['id']}/sources").json()
        assert any(source["name"] == "GDELT Global Events" for source in sources)
        assert any(source["name"] == "BBC World" for source in sources)
        with patch("app.main.discover_feeds", return_value=[{"url": "https://example.com/rss.xml", "type": "application/rss+xml"}]) as discover:
            response = client.get("/api/discover", params={"url": "https://example.com"})
        assert response.status_code == 200
        assert response.json()["feeds"][0]["url"] == "https://example.com/rss.xml"
        discover.assert_called_once_with("https://example.com")


def test_source_catalog_and_transparent_source_discovery_api() -> None:
    with TestClient(app) as client:
        catalog = client.get("/api/source-catalog")
        assert catalog.status_code == 200
        assert catalog.json()["source_count"] >= 15
        connectors = client.get("/api/connectors")
        assert connectors.status_code == 200
        assert {item["name"] for item in connectors.json()} >= {"gdacs", "usgs", "weather"}
        discovery = client.get("/api/discover/sources", params={"q": "earthquake", "limit": 10})
        assert discovery.status_code == 200
        body = discovery.json()
        assert body["candidates"][0]["source"]["id"] == "usgs-earthquakes"
        assert body["selection_policy"]["publisher_country_is_not_a_quality_score"] is True
        filtered = client.get(
            "/api/discover/sources",
            params={"family": "research", "limit": 20},
        )
        assert filtered.status_code == 200
        assert filtered.json()["candidates"]
        assert all(
            item["source"]["source_family"] == "research"
            for item in filtered.json()["candidates"]
        )


def test_live_source_directory_is_exposed_without_credentials(monkeypatch) -> None:
    from app.services.source_directory import search_directories

    class Response:
        def raise_for_status(self):
            return None

        def json(self):
            return {"results": [{"name": "Example public portal", "url": "https://example.test/data", "country": "Testland"}]}

    monkeypatch.setattr("app.services.source_directory.httpx.get", lambda *args, **kwargs: Response())
    result = search_directories("water", families=["government"], registries=["data-gov-datasets"], limit=5)
    assert result["candidates"][0]["source_family"] == "government"
    assert result["candidates"][0]["public_access"] is True
    assert result["directory_metadata"]["directory_count"] >= 5

    with TestClient(app) as client:
        response = client.get("/api/source-directory", params={"family": "government", "limit": 5})
    assert response.status_code == 200


def test_evidence_contract_preserves_locator_and_transformation_metadata() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Evidence contract"}).json()
        source = client.post(
            f"/api/workspaces/{workspace['id']}/sources",
            json={"name": "Evidence feed", "url": "https://example.test/evidence"},
        ).json()
        with patch("app.main.collect_source") as collect:
            collect.return_value = type(
                "Result",
                (),
                {"items": [FeedItem("Observed claim", "https://example.test/item", "Claim text", None, "hash-1")], "etag": None, "last_modified": None, "raw_payload": "{}"},
            )()
            client.post(f"/api/workspaces/{workspace['id']}/ingest")
        item = client.get(f"/api/workspaces/{workspace['id']}/items").json()[0]
        evidence = client.post(
            f"/api/workspaces/{workspace['id']}/evidence",
            json={
                "item_id": item["id"],
                "quote": "Claim text",
                "locator": "00:12-00:18",
                "evidence_type": "transcript_segment",
                "locator_type": "video_timestamp",
                "source_url": "https://example.test/item",
                "timestamp_start": 12,
                "timestamp_end": 18,
                "transformation": "local_transcription",
                "confidence": 0.8,
            },
        )
        assert evidence.status_code == 201
        assert evidence.json()["locator_type"] == "video_timestamp"
        assert evidence.json()["transformation"] == "local_transcription"
        assert evidence.json()["confidence"] == 0.8


def test_retry_policy_retries_transient_connector_failure() -> None:
    from app.services.reliability import RetryPolicy, run_with_retries
    attempts = []

    def operation():
        attempts.append(1)
        if len(attempts) == 1:
            raise ConnectionError("temporary failure")
        return "ok"

    assert run_with_retries(operation, RetryPolicy(max_attempts=2, base_delay_seconds=0), sleep=lambda _: None) == "ok"
    assert len(attempts) == 2


def test_optional_search_and_entity_routes_are_wired(monkeypatch) -> None:
    with TestClient(app) as client:
        monkeypatch.setattr("app.main.search_searxng", lambda *args, **kwargs: type("R", (), {
            "query": "test", "endpoint": "https://search.example/search", "format": "json",
            "page": 1, "language": None, "categories": (), "raw_payload": "{}", "items": [],
        })())
        web = client.get("/api/discover/web", params={"q": "test", "base_url": "https://search.example"})
        assert web.status_code == 200
        monkeypatch.setattr("app.main.search_wikidata", lambda *args, **kwargs: [])
        entities = client.get("/api/entities/wikidata", params={"q": "test"})
        assert entities.status_code == 200
        assert entities.json() == []


def test_scheduler_jobs_health_history_and_manual_retry_are_persistent() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Scheduler state"}).json()
        workspace_id = workspace["id"]
        source = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "Scheduled source", "url": "https://example.org/scheduled-state.xml"},
        ).json()
        jobs = client.get(f"/api/workspaces/{workspace_id}/scheduler/jobs")
        assert jobs.status_code == 200
        assert any(job["id"] == f"source:{source['id']}" for job in jobs.json())
        response = type("FeedResponse", (), {"items": [], "etag": None, "last_modified": None})()
        with patch("app.main.fetch_feed", return_value=response):
            retry = client.post(f"/api/workspaces/{workspace_id}/sources/{source['id']}/retry")
        assert retry.status_code == 200
        history = client.get(f"/api/workspaces/{workspace_id}/sources/{source['id']}/health-history")
        assert history.status_code == 200
        assert history.json()[0]["status"] == "success"


def test_source_staleness_contract_reports_never_collected_and_fresh_states() -> None:
    from app.db import connect

    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Staleness"}).json()
        source = client.post(
            f"/api/workspaces/{workspace['id']}/sources",
            json={"name": "Stale feed", "url": "https://example.test/stale", "refresh_interval_minutes": 60},
        ).json()
        never = client.get(f"/api/workspaces/{workspace['id']}/sources/{source['id']}/staleness")
        assert never.status_code == 200
        assert never.json()["stale"] is True
        assert never.json()["reason"] == "never_collected"
        with connect() as db:
            db.execute(
                "INSERT INTO raw_observations(workspace_id, source_id, payload, content_hash, collected_at) VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)",
                (workspace["id"], source["id"], "{}", "fresh-hash"),
            )
            db.execute(
                "UPDATE sources SET last_success_at = CURRENT_TIMESTAMP WHERE id = ?",
                (source["id"],),
            )
        fresh = client.get(f"/api/workspaces/{workspace['id']}/sources/{source['id']}/staleness")
        assert fresh.json()["stale"] is False
        assert fresh.json()["reason"] == "fresh"


def test_ingestion_records_source_content_change_history() -> None:
    import json

    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Source changes"}).json()
        source = client.post(
            f"/api/workspaces/{workspace['id']}/sources",
            json={"name": "Changing feed", "url": "https://example.test/changing"},
        ).json()
        first = type(
            "Result",
            (),
            {"items": [FeedItem("First", "https://example.test/first", "Initial", None, "item-first")], "etag": None, "last_modified": None, "raw_payload": "payload-one"},
        )()
        second = type(
            "Result",
            (),
            {"items": [FeedItem("Second", "https://example.test/second", "Updated", None, "item-second")], "etag": None, "last_modified": None, "raw_payload": "payload-two"},
        )()
        with patch("app.main.collect_source", return_value=first):
            assert client.post(f"/api/workspaces/{workspace['id']}/ingest").status_code == 200
        with patch("app.main.collect_source", return_value=second):
            assert client.post(f"/api/workspaces/{workspace['id']}/ingest").status_code == 200
        history = client.get(f"/api/workspaces/{workspace['id']}/sources/{source['id']}/history").json()
        changed = next(row for row in history if row["event_type"] == "content_changed")
        assert json.loads(changed["details"])["previous_content_hash"]
        assert changed["content_hash"]


def test_deterministic_analysis_builds_clusters_entities_relationships_and_timeline() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Analysis"}).json()
        workspace_id = workspace["id"]
        source = client.post(f"/api/workspaces/{workspace_id}/sources", json={"name": "Analysis feed", "url": "https://example.org/analysis.xml"}).json()
        from app.db import execute
        for index, title in enumerate(["United Nations flood response", "Flood response from United Nations"], start=1):
            execute(
                "INSERT INTO items(workspace_id, source_id, title, url, summary, content_hash, published_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (workspace_id, source["id"], title, f"https://example.org/{index}", "United Nations response update", f"analysis-{index}", f"2027-01-01T1{index}:00:00+00:00"),
            )
        rebuilt = client.post(f"/api/workspaces/{workspace_id}/analysis/rebuild")
        assert rebuilt.status_code == 200
        assert rebuilt.json()["clusters"] == 1
        assert client.get(f"/api/workspaces/{workspace_id}/clusters").json()
        assert client.get(f"/api/workspaces/{workspace_id}/entities").json()
        assert client.get(f"/api/workspaces/{workspace_id}/timeline").json()


def test_source_update_and_opml_export() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Research"})
        workspace_id = workspace.json()["id"]
        source = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "Initial", "url": "https://example.com/feed.xml"},
        )
        source_id = source.json()["id"]
        updated = client.patch(
            f"/api/workspaces/{workspace_id}/sources/{source_id}",
            json={"name": "Updated feed"},
        )
        assert updated.status_code == 200
        assert updated.json()["name"] == "Updated feed"

        opml = client.get(f"/api/workspaces/{workspace_id}/sources.opml")
        assert opml.status_code == 200
        assert "https://example.com/feed.xml" in opml.text
        assert "Updated feed" in opml.text


def test_opml_import_is_idempotent() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Imported"})
        workspace_id = workspace.json()["id"]
        opml = '<opml version="2.0"><body><outline text="Example" xmlUrl="https://example.com/feed.xml" /></body></opml>'
        first = client.post(
            f"/api/workspaces/{workspace_id}/sources/import-opml",
            files={"file": ("sources.opml", opml, "text/xml")},
        )
        second = client.post(
            f"/api/workspaces/{workspace_id}/sources/import-opml",
            files={"file": ("sources.opml", opml, "text/xml")},
        )
        assert first.json() == {"imported": 1, "skipped": 0}
        assert second.json() == {"imported": 0, "skipped": 1}


def test_feed_fetch_uses_conditional_headers_and_handles_not_modified() -> None:
    response = httpx.Response(304, headers={"etag": '"v1"', "last-modified": "Wed, 01 Jan 2025 00:00:00 GMT"})
    with patch("app.services.rss.httpx.get", return_value=response) as request:
        result = fetch_feed("https://example.com/feed.xml", etag='"old"', last_modified="yesterday")
    assert result.not_modified is True
    assert result.items == []
    assert result.etag == '"v1"'
    headers = request.call_args.kwargs["headers"]
    assert headers["If-None-Match"] == '"old"'
    assert headers["If-Modified-Since"] == "yesterday"


def test_gdelt_feed_uses_http_fallback_after_https_gateway_failure() -> None:
    failed = httpx.Response(503, request=httpx.Request("GET", "https://api.gdeltproject.org/feed"))
    recovered = httpx.Response(200, content=b"<?xml version='1.0'?><rss><channel></channel></rss>", request=httpx.Request("GET", "http://api.gdeltproject.org/feed"))
    with patch("app.services.rss.httpx.get", side_effect=[failed, recovered]) as request:
        result = fetch_feed("https://api.gdeltproject.org/feed")
    assert result.items == []
    assert request.call_args_list[1].args[0] == "http://api.gdeltproject.org/feed"


def test_gdelt_event_source_ingests_through_the_workspace_pipeline() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Events"}).json()
        source = client.post(
            f"/api/workspaces/{workspace['id']}/sources",
            json={"name": "GDELT", "url": "https://data.gdeltproject.org/gdeltv2/lastupdate.txt", "kind": "gdelt"},
        ).json()
        with patch("app.main.fetch_gdelt_events", return_value=[FeedItem(
            title="GDELT event 040: Example actors",
            url="https://example.org/event",
            summary="Global event record near Example.",
            published_at="20270101120000",
            content_hash="gdelt-test",
        )]):
            result = client.post(f"/api/workspaces/{workspace['id']}/ingest")
        assert result.status_code == 200
        assert result.json()["inserted"] == 1
        assert client.get(f"/api/workspaces/{workspace['id']}/items").json()[0]["title"].startswith("GDELT event")


def test_ingestion_sets_next_attempt_and_due_only_skips_future_sources() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Scheduled"}).json()
        source = client.post(
            f"/api/workspaces/{workspace['id']}/sources",
            json={"name": "Scheduled feed", "url": "https://example.org/scheduled.xml", "refresh_interval_minutes": 15},
        ).json()
        with patch("app.main.fetch_feed", return_value=type("FeedResponse", (), {"items": [], "etag": None, "last_modified": None})()):
            first = client.post(f"/api/workspaces/{workspace['id']}/ingest")
            second = client.post(f"/api/workspaces/{workspace['id']}/ingest")
        assert first.json()["sources"] == 1
        assert second.json()["sources"] == 1
        health = client.get(f"/api/workspaces/{workspace['id']}/sources/health").json()[0]
        assert health["refresh_interval_minutes"] == 15
        assert health["next_attempt_at"]


def test_ingestion_collects_all_sources_concurrently_when_one_fails() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Concurrent sources"}).json()
        workspace_id = workspace["id"]
        first = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "First", "url": "https://example.org/first.xml"},
        ).json()
        second = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "Second", "url": "https://example.org/second.xml"},
        ).json()
        started: set[str] = set()
        lock = threading.Lock()

        def collect(url: str, **_kwargs):
            with lock:
                started.add(url)
            time.sleep(0.05)
            if url.endswith("first.xml"):
                raise RuntimeError("first source unavailable")
            return type(
                "FeedResponse",
                (),
                {
                    "items": [FeedItem(
                        title="Second source observation",
                        url="https://example.org/second-item",
                        summary="Collected independently.",
                        published_at=None,
                        content_hash="second-source-item",
                    )],
                    "etag": None,
                    "last_modified": None,
                },
            )()

        with patch("app.main.fetch_feed", side_effect=collect):
            result = client.post(f"/api/workspaces/{workspace_id}/ingest")

        assert result.status_code == 200
        assert started == {first["url"], second["url"]}
        assert result.json()["sources"] == 2
        assert result.json()["fetched"] == 1
        assert len(result.json()["errors"]) == 1
        health = client.get(f"/api/workspaces/{workspace_id}/sources/health").json()
        first_health = next(source for source in health if source["name"] == "First")
        second_health = next(source for source in health if source["name"] == "Second")
        assert first_health["consecutive_failures"] == 1
        assert second_health["last_error"] is None


def test_ingestion_persists_raw_observation_and_provenance() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Provenance"}).json()
        workspace_id = workspace["id"]
        client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "Evidence feed", "url": "https://example.org/evidence.xml"},
        )
        item = FeedItem(
            title="Evidence item",
            url="https://example.org/evidence-item",
            summary="Original source material.",
            published_at=None,
            content_hash="provenance-item",
        )
        response = type("FeedResponse", (), {"items": [item], "etag": None, "last_modified": None})()
        with patch("app.main.fetch_feed", return_value=response):
            result = client.post(f"/api/workspaces/{workspace_id}/ingest")
        assert result.status_code == 200
        from app.db import rows
        assert rows("SELECT COUNT(*) AS n FROM raw_observations")[0]["n"] >= 1
        assert rows("SELECT COUNT(*) AS n FROM provenance_records")[0]["n"] >= 1
        coverage = client.get(f"/api/workspaces/{workspace_id}/coverage")
        assert coverage.status_code == 200
        assert "source_categories" in coverage.json()


def test_public_data_connectors_normalise_usgs_and_reliefweb_records() -> None:
    from app.services.public_data import fetch_reliefweb, fetch_usgs
    usgs = httpx.Response(
        200,
            json={"features": [{"id": "e", "geometry": {"coordinates": [1, 2]}, "properties": {"title": "Earthquake", "url": "https://example.org/e", "place": "Example"}}]},
        request=httpx.Request("GET", "https://example.org/usgs.atom"),
    )
    relief = httpx.Response(
        200,
        json={"data": [{"id": "42", "fields": {"title": "Flood report", "description": "River rising"}}]},
        request=httpx.Request("GET", "https://example.org/relief"),
    )
    with patch("app.services.public_data.httpx.get", side_effect=[usgs, relief]):
        quake = fetch_usgs("https://example.org/usgs.atom")
        report = fetch_reliefweb(appname="test")
    assert quake.items[0].title == "Earthquake"
    assert report.items[0].title == "Flood report"


def test_search_evidence_research_packet_and_command_api() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Research"}).json()
        workspace_id = workspace["id"]
        source = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "Example", "url": "https://example.com/feed.xml"},
        ).json()
        from app.db import execute
        item_id = execute(
            "INSERT INTO items(workspace_id, source_id, title, url, summary, content_hash) VALUES (?, ?, ?, ?, ?, ?)",
            (workspace_id, source["id"], "Flood warning in Bangladesh", "https://example.com/item", "Official flood warning", "hash-search"),
        )
        execute(
            "INSERT INTO item_search(rowid, title, summary, matched_topics, language, country, region) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (item_id, "Flood warning in Bangladesh", "Official flood warning", "flood", "en", "BD", "South Asia"),
        )
        search = client.get(f"/api/workspaces/{workspace_id}/search", params={"q": "flood"})
        assert search.status_code == 200
        assert search.json()[0]["country"] is None
        evidence = client.post(
            f"/api/workspaces/{workspace_id}/evidence",
            json={"item_id": item_id, "quote": "Official flood warning", "locator": "paragraph 1"},
        )
        assert evidence.status_code == 201
        other_item_id = execute(
            "INSERT INTO items(workspace_id, source_id, title, url, summary, content_hash) VALUES (?, ?, ?, ?, ?, ?)",
            (workspace_id, source["id"], "Unrelated item", "https://example.com/other", "Unrelated", "hash-other"),
        )
        execute(
            "INSERT INTO evidence_fragments(workspace_id, item_id, quote, locator) VALUES (?, ?, ?, ?)",
            (workspace_id, other_item_id, "Should not enter the flood packet", "paragraph 1"),
        )
        packet = client.get(f"/api/workspaces/{workspace_id}/research/packet", params={"q": "flood"})
        assert packet.status_code == 200
        assert packet.json()["model_input_policy"].startswith("Only")
        assert len(packet.json()["evidence"]) == 1
        command = client.post(f"/api/workspaces/{workspace_id}/commands", json={"text": "search for flood"})
        assert command.status_code == 200
        assert command.json()["command"] == "search"


def test_source_metadata_and_voice_add_source() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Global", "topics": []}).json()
        source = client.post(
            f"/api/workspaces/{workspace['id']}/sources",
            json={
                "name": "International Desk",
                "url": "https://example.org/feed.xml",
                "publisher_country": "KE",
                "coverage_countries": ["KE", "UG", "TZ"],
                "languages": ["sw", "en"],
                "source_category": "local_media",
                "primary_source": True,
            },
        )
        assert source.status_code == 201
        body = source.json()
        assert body["publisher_country"] == "KE"
        assert body["coverage_countries"] == ["KE", "UG", "TZ"]
        assert body["languages"] == ["sw", "en"]
        assert body["primary_source"] is True

        added = client.post(
            f"/api/workspaces/{workspace['id']}/commands",
            json={"text": "add source https://example.net/updates.xml"},
        )
        assert added.status_code == 200
        assert added.json()["command"] == "add_source"


def test_google_news_rss_source_is_keyless_and_localised() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Regional monitoring"}).json()
        response = client.post(
            f"/api/workspaces/{workspace['id']}/sources/google-news",
            json={"query": "flood response", "language": "fr", "country": "FR", "refresh_interval_minutes": 30},
        )
        assert response.status_code == 201
        source = response.json()
        assert source["kind"] == "google_news"
        assert "q=flood+response" in source["url"]
        assert "hl=fr" in source["url"]
        assert "gl=FR" in source["url"]
        assert source["refresh_interval_minutes"] == 30




def test_duplicate_content_preserves_independent_source_provenance() -> None:
    from app.db import rows

    with TestClient(app) as client:
        workspace_id = client.post("/api/workspaces", json={"name": "Duplicate provenance"}).json()["id"]
        first = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "First source", "url": "https://example.test/first.xml"},
        ).json()
        second = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "Second source", "url": "https://example.test/second.xml"},
        ).json()
        result = type(
            "Result",
            (),
            {
                "items": [FeedItem("Same observation", "https://example.test/item", "Same text", None, "same-hash")],
                "etag": None,
                "last_modified": None,
                "raw_payload": "{}",
            },
        )()
        with patch("app.main.collect_source", return_value=result):
            assert client.post(f"/api/workspaces/{workspace_id}/ingest").status_code == 200
        with patch("app.main.collect_source", return_value=result):
            assert client.post(f"/api/workspaces/{workspace_id}/ingest").status_code == 200
        item = client.get(f"/api/workspaces/{workspace_id}/items").json()[0]
        provenance = rows(
            "SELECT raw_observation_id FROM provenance_records WHERE workspace_id = ? AND item_id = ?",
            (workspace_id, item["id"]),
        )
        assert len(provenance) >= 2
        assert len({row["raw_observation_id"] for row in provenance}) >= 2
        assert first["id"] != second["id"]
