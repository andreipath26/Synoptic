from datetime import datetime, timedelta, timezone

from fastapi.testclient import TestClient

from app import db
from app.main import app


def _workspace(client: TestClient) -> int:
    response = client.post("/api/workspaces", json={"name": "Voice safety"})
    assert response.status_code == 201
    return response.json()["id"]


def test_voice_preview_has_no_side_effect_and_confirm_uses_canonical_command_path() -> None:
    with TestClient(app) as client:
        workspace_id = _workspace(client)
        preview = client.post(
            f"/api/workspaces/{workspace_id}/commands",
            json={"text": "add source https://example.test/voice.xml", "action": "preview"},
        )
        assert preview.status_code == 200
        body = preview.json()
        assert body["status"] == "preview_ready"
        assert body["command"] == "add_source"
        assert body["session_id"] and body["confirmation_token"]
        assert client.get(f"/api/workspaces/{workspace_id}/sources").json() == []

        confirmed = client.post(
            f"/api/workspaces/{workspace_id}/commands",
            json={
                "text": body["text"],
                "action": "confirm",
                "session_id": body["session_id"],
                "confirmation_token": body["confirmation_token"],
            },
        )
        assert confirmed.status_code == 200
        assert confirmed.json()["status"] == "executed"
        assert len(client.get(f"/api/workspaces/{workspace_id}/sources").json()) == 1

        replay = client.post(
            f"/api/workspaces/{workspace_id}/commands",
            json={
                "text": body["text"],
                "action": "confirm",
                "session_id": body["session_id"],
                "confirmation_token": body["confirmation_token"],
            },
        )
        assert replay.status_code == 409


def test_voice_cancel_prevents_execution_and_is_audited() -> None:
    with TestClient(app) as client:
        workspace_id = _workspace(client)
        body = client.post(
            f"/api/workspaces/{workspace_id}/commands",
            json={"text": "add source https://example.test/cancel.xml", "action": "preview"},
        ).json()
        cancelled = client.post(
            f"/api/workspaces/{workspace_id}/commands",
            json={
                "text": body["text"],
                "action": "cancel",
                "session_id": body["session_id"],
                "confirmation_token": body["confirmation_token"],
            },
        )
        assert cancelled.status_code == 200
        assert cancelled.json()["status"] == "cancelled"
        assert client.get(f"/api/workspaces/{workspace_id}/sources").json() == []
        audit = client.get(f"/api/workspaces/{workspace_id}/command-audit").json()
        assert [event["event_type"] for event in audit[:2]] == ["cancelled", "previewed"]
        assert all(event["session_id"] == body["session_id"] for event in audit[:2])


def test_voice_preview_rejects_stale_text_and_expired_session() -> None:
    with TestClient(app) as client:
        workspace_id = _workspace(client)
        body = client.post(
            f"/api/workspaces/{workspace_id}/commands",
            json={"text": "search for water", "action": "preview"},
        ).json()
        stale = client.post(
            f"/api/workspaces/{workspace_id}/commands",
            json={
                "text": "search for oil",
                "action": "confirm",
                "session_id": body["session_id"],
                "confirmation_token": body["confirmation_token"],
            },
        )
        assert stale.status_code == 409
        assert "no longer matches" in stale.json()["detail"]

        expired = client.post(
            f"/api/workspaces/{workspace_id}/commands",
            json={"text": "show what changed", "action": "preview"},
        ).json()
        expired_at = (datetime.now(timezone.utc) - timedelta(seconds=1)).isoformat()
        db.execute("UPDATE command_sessions SET expires_at = ? WHERE id = ?", (expired_at, expired["session_id"]))
        response = client.post(
            f"/api/workspaces/{workspace_id}/commands",
            json={
                "text": expired["text"],
                "action": "confirm",
                "session_id": expired["session_id"],
                "confirmation_token": expired["confirmation_token"],
            },
        )
        assert response.status_code == 409
        assert "expired" in response.json()["detail"]
