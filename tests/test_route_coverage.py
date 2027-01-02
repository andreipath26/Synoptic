"""Direct API route and failure-state qualification for existing behavior."""
from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app
from app.services.rss import FeedItem


def _workspace(client: TestClient) -> int:
    response = client.post("/api/workspaces", json={"name": "Route qualification"})
    assert response.status_code == 201, response.text
    return response.json()["id"]


def _source(client: TestClient, workspace_id: int) -> dict:
    response = client.post(
        f"/api/workspaces/{workspace_id}/sources",
        json={"name": "Qualification feed", "url": "https://example.test/qualification.xml"},
    )
    assert response.status_code == 201, response.text
    return response.json()


def _item(client: TestClient, workspace_id: int, source_id: int) -> dict:
    result = type(
        "FeedResult",
        (),
        {
            "items": [
                FeedItem(
                    "Qualification observation",
                    "https://example.test/observation",
                    "Observed route behavior",
                    None,
                    "qualification-item",
                )
            ],
            "etag": None,
            "last_modified": None,
            "raw_payload": "{}",
        },
    )()
    with patch("app.main.collect_source", return_value=result):
        response = client.post(f"/api/workspaces/{workspace_id}/ingest")
    assert response.status_code == 200, response.text
    items = client.get(f"/api/workspaces/{workspace_id}/items").json()
    assert len(items) == 1
    assert items[0]["source_id"] == source_id
    return items[0]


def test_existing_route_surface_and_failure_states_are_directly_qualified():
    with TestClient(app) as client:
        workspace_id = _workspace(client)
        source = _source(client, workspace_id)

        assert client.get("/api/workspaces").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/sources").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/sources/health").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/ingestion-runs").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/scheduler/jobs").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/items").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/clusters").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/incidents/suggestions").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/entities").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/timeline").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/coverage").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/graph").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/claims").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/annotations").status_code == 200
        assert client.get(
            f"/api/workspaces/{workspace_id}/research/packet", params={"q": "qualification"}
        ).status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/export").status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/sources.opml").status_code == 200

        duplicate = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "Duplicate", "url": source["url"]},
        )
        assert duplicate.status_code == 409
        assert client.get("/api/discover", params={"url": "ftp://example.test"}).status_code == 400
        assert client.get("/api/discover/web", params={"q": "", "base_url": "https://search.example"}).status_code == 422
        assert client.get("/api/entities/wikidata", params={"q": ""}).status_code == 422

        missing = 999999
        assert client.patch(f"/api/workspaces/{missing}", json={"name": "Missing"}).status_code == 404
        assert client.get(f"/api/workspaces/{missing}/sources").status_code == 404
        assert client.get(f"/api/workspaces/{missing}/items").status_code == 404
        assert client.get(f"/api/workspaces/{missing}/evidence").status_code == 404
        assert client.get(f"/api/workspaces/{missing}/export").status_code == 404
        assert client.get(
            f"/api/workspaces/{workspace_id}/sources/{missing}/health-history"
        ).status_code == 404
        assert client.post(
            f"/api/workspaces/{workspace_id}/sources/{missing}/retry"
        ).status_code == 404

        item = _item(client, workspace_id, source["id"])
        evidence = client.post(
            f"/api/workspaces/{workspace_id}/evidence",
            json={"item_id": item["id"], "quote": "Observed route behavior", "locator": "p1"},
        )
        assert evidence.status_code == 201, evidence.text
        evidence_id = evidence.json()["id"]
        assert client.get(
            f"/api/workspaces/{workspace_id}/evidence/{evidence_id}/location"
        ).status_code == 404
        location = client.post(
            f"/api/workspaces/{workspace_id}/evidence/{evidence_id}/location",
            json={"locator_type": "document_range", "page": 1},
        )
        assert location.status_code == 201, location.text
        assert client.get(
            f"/api/workspaces/{workspace_id}/evidence/{evidence_id}/location"
        ).status_code == 200

        claim = client.post(
            f"/api/workspaces/{workspace_id}/claims",
            json={"statement": "The route exists", "evidence_ids": [evidence_id]},
        )
        assert claim.status_code == 201, claim.text
        assert client.get(
            f"/api/workspaces/{workspace_id}/claims", params={"status": "open"}
        ).status_code == 200
        annotation = client.post(
            f"/api/workspaces/{workspace_id}/annotations",
            json={
                "target_type": "claim",
                "target_id": claim.json()["id"],
                "annotation_type": "question",
                "body": "Verify independently",
            },
        )
        assert annotation.status_code == 201, annotation.text
        assert client.get(f"/api/workspaces/{workspace_id}/annotations").status_code == 200

        question = client.post(
            f"/api/workspaces/{workspace_id}/research/questions",
            json={"question": "What route behavior is present?"},
        )
        assert question.status_code == 201, question.text
        assert question.json()["workspace_id"] == workspace_id

        assert client.post(
            f"/api/workspaces/{workspace_id}/commands",
            json={"text": "delete source https://example.test/other.xml"},
        ).json()["status"] == "confirmation_required"
        assert client.post(
            f"/api/workspaces/{workspace_id}/commands",
            json={"text": "help"},
        ).json()["status"] == "ok"

        invalid_opml = client.post(
            f"/api/workspaces/{workspace_id}/sources/import-opml",
            files={"file": ("invalid.opml", b"<opml>", "text/xml")},
        )
        assert invalid_opml.status_code == 400
        deleted = client.delete(
            f"/api/workspaces/{workspace_id}/sources/{source['id']}"
        )
        assert deleted.status_code == 204
        assert client.get(f"/api/workspaces/{workspace_id}/sources").json() == []


def test_import_file_rejects_unknown_workspace_and_invalid_filename():
    with TestClient(app) as client:
        assert client.post(
            "/api/workspaces/999999/imports/file",
            files={"file": ("note.md", b"note", "text/markdown")},
        ).status_code == 404
        workspace_id = _workspace(client)
        response = client.post(
            f"/api/workspaces/{workspace_id}/imports/file",
            files={"file": ("", b"note", "text/plain")},
        )
        assert response.status_code in {400, 422}


def test_workspace_and_source_validation_returns_client_errors():
    with TestClient(app) as client:
        workspace_id = _workspace(client)
        assert client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "Bad", "url": "not-a-url"},
        ).status_code == 422
        assert client.get(
            f"/api/workspaces/{workspace_id}/search", params={"q": ""}
        ).status_code == 422
        assert client.get(
            f"/api/workspaces/{workspace_id}/items", params={"limit": 0}
        ).status_code == 422
