from fastapi.testclient import TestClient

from app.main import app


def test_evidence_contract_history_verification_and_geospatial_awareness() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Completion batch"}).json()
        workspace_id = workspace["id"]
        source = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "Initial", "url": "https://example.test/feed", "kind": "text"},
        ).json()
        updated = client.patch(f"/api/workspaces/{workspace_id}/sources/{source['id']}", json={"name": "Updated"})
        assert updated.status_code == 200
        assert client.get(f"/api/workspaces/{workspace_id}/sources/{source['id']}/history").json()[-1]["event_type"] == "created"
        from app.db import execute
        item_id = execute(
            "INSERT INTO items(workspace_id, source_id, title, url, summary, content_hash) VALUES (?, ?, ?, ?, ?, ?)",
            (workspace_id, source["id"], "Flood report in Iraq", "https://example.test/item", "Flood report", "completion-item"),
        )
        evidence = client.post(
            f"/api/workspaces/{workspace_id}/evidence",
            json={"item_id": item_id, "quote": "Flood report", "evidence_role": "extraction", "origin": "parser", "locator_type": "paragraph"},
        ).json()
        assert evidence["evidence_role"] == "extraction"
        claim = client.post(f"/api/workspaces/{workspace_id}/claims", json={"statement": "A flood was reported", "evidence_ids": [evidence["id"]]}).json()
        verification = client.get(f"/api/workspaces/{workspace_id}/verification").json()
        assert verification["claims"][0]["id"] == claim["id"]
        location = client.post(f"/api/workspaces/{workspace_id}/geospatial/locations", json={"label": "Baghdad", "latitude": 33.3152, "longitude": 44.3661, "source": "explicit"}).json()
        linked = client.post(f"/api/workspaces/{workspace_id}/geospatial/items/{item_id}/link", json={"location_id": location["id"]})
        assert linked.status_code == 201
        assert len(client.get(f"/api/workspaces/{workspace_id}/map/markers").json()) == 1
        area = client.get(f"/api/workspaces/{workspace_id}/area-awareness", params={"latitude": 33.3152, "longitude": 44.3661, "radius_km": 5}).json()
        assert len(area["markers"]) == 1
        route = client.post(f"/api/workspaces/{workspace_id}/route-awareness", json={"waypoints": [[33.3, 44.36]], "radius_km": 10}).json()
        assert route["findings"]


def test_alias_aware_graph_rebuild_persists_stable_entities() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Graph completion"}).json()
        source = client.post(f"/api/workspaces/{workspace['id']}/sources", json={"name": "Feed", "url": "https://example.test/graph"}).json()
        from app.db import execute
        execute("INSERT INTO items(workspace_id, source_id, title, url, summary, content_hash) VALUES (?, ?, ?, ?, ?, ?)", (workspace["id"], source["id"], "United Nations update", "https://example.test/1", "United Nations", "graph-completion"))
        rebuilt = client.post(f"/api/workspaces/{workspace['id']}/analysis/rebuild")
        assert rebuilt.status_code == 200
        entities = client.get(f"/api/workspaces/{workspace['id']}/entities").json()
        assert entities and entities[0]["stable_id"]
