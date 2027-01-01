import os
import tempfile
from unittest.mock import patch

database_file = tempfile.NamedTemporaryFile(suffix=".sqlite3", delete=False)
database_file.close()
os.environ["SYNOPTIC_DATABASE"] = database_file.name

from fastapi.testclient import TestClient
import httpx

from app.main import app
from app.services.rss import fetch_feed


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
        assert workspace.json()["topics"] == ["python", "security"]

        source = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "Example feed", "url": "https://example.com/feed.xml"},
        )
        assert source.status_code == 201
        assert source.json()["kind"] == "rss"

        items = client.get(f"/api/workspaces/{workspace_id}/items")
        assert items.status_code == 200
        assert items.json() == []


def test_default_workspace_and_feed_discovery() -> None:
    with TestClient(app) as client:
        workspaces = client.get("/api/workspaces").json()
        assert any(workspace["name"] == "World Now" for workspace in workspaces)
        with patch("app.main.discover_feeds", return_value=[{"url": "https://example.com/rss.xml", "type": "application/rss+xml"}]) as discover:
            response = client.get("/api/discover", params={"url": "https://example.com"})
        assert response.status_code == 200
        assert response.json()["feeds"][0]["url"] == "https://example.com/rss.xml"
        discover.assert_called_once_with("https://example.com")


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
