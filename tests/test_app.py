import os
import tempfile

database_file = tempfile.NamedTemporaryFile(suffix=".sqlite3", delete=False)
database_file.close()
os.environ["SYNOPTIC_DATABASE"] = database_file.name

from fastapi.testclient import TestClient

from app.main import app


def test_health() -> None:
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"


def test_workspace_and_source_lifecycle() -> None:
    with TestClient(app) as client:
        workspace = client.post(
            "/api/workspaces",
            json={"name": "Open source security", "topics": ["security", "python"]},
        )
        assert workspace.status_code == 201
        workspace_id = workspace.json()["id"]

        source = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "Example feed", "url": "https://example.com/feed.xml"},
        )
        assert source.status_code == 201
        assert source.json()["kind"] == "rss"

        items = client.get(f"/api/workspaces/{workspace_id}/items")
        assert items.status_code == 200
        assert items.json() == []
