from fastapi.testclient import TestClient

from app.main import app


def test_workflow_completion_api_covers_alerts_hypotheses_chronology_field_and_offline_queue():
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Workflow completion"}).json()
        workspace_id = workspace["id"]
        source = client.post(
            f"/api/workspaces/{workspace_id}/sources",
            json={"name": "Test source", "url": "https://example.test/feed.xml"},
        ).json()
        item = client.post(
            f"/api/workspaces/{workspace_id}/webhooks/{source['id']}",
            json={
                "title": "Flood warning issued for the river basin",
                "url": "https://example.test/flood",
                "summary": "Authorities report rising water levels.",
            },
        )
        assert item.status_code == 201, item.text

        follow = client.post(
            f"/api/workspaces/{workspace_id}/follow",
            json={"name": "Flood monitoring", "scope": "river basin"},
        ).json()
        rule = client.post(
            f"/api/workspaces/{workspace_id}/follow/{follow['id']}/rules",
            json={"include_terms": ["flood"], "exclude_terms": ["rumour"]},
        )
        assert rule.status_code == 201, rule.text
        evaluated = client.post(f"/api/workspaces/{workspace_id}/follow/{follow['id']}/evaluate")
        assert evaluated.status_code == 200, evaluated.text
        assert len(evaluated.json()["alerts"]) == 1
        alert_id = evaluated.json()["alerts"][0]["id"]
        acknowledged = client.post(f"/api/workspaces/{workspace_id}/alerts/{alert_id}/acknowledge")
        assert acknowledged.status_code == 200
        assert acknowledged.json()["status"] == "acknowledged"

        research = client.post(
            f"/api/workspaces/{workspace_id}/research",
            json={"name": "Flood causes"},
        ).json()
        hypothesis = client.post(
            f"/api/workspaces/{workspace_id}/research/{research['id']}/hypotheses",
            json={"statement": "Rainfall is the primary driver", "confidence": 0.7},
        )
        assert hypothesis.status_code == 201
        assert client.get(
            f"/api/workspaces/{workspace_id}/research/{research['id']}/hypotheses"
        ).json()[0]["statement"] == "Rainfall is the primary driver"

        incident = client.post(
            f"/api/workspaces/{workspace_id}/incident",
            json={"title": "River incident"},
        ).json()
        event = client.post(
            f"/api/workspaces/{workspace_id}/incident/{incident['id']}/events",
            json={"summary": "Water crossed the eastern road", "event_time": "2027-01-01T10:00:00Z"},
        )
        assert event.status_code == 201
        chronology = client.get(
            f"/api/workspaces/{workspace_id}/incident/{incident['id']}/chronology"
        )
        assert chronology.status_code == 200
        assert chronology.json()[0]["summary"] == "Water crossed the eastern road"
        updated = client.patch(
            f"/api/workspaces/{workspace_id}/incident/{incident['id']}",
            json={"status": "monitoring"},
        )
        assert updated.status_code == 200
        assert updated.json()["status"] == "monitoring"

        field = client.post(
            f"/api/workspaces/{workspace_id}/field",
            json={"name": "Relief route"},
        ).json()
        report = client.post(
            f"/api/workspaces/{workspace_id}/field/{field['id']}/reports",
            json={"title": "Road blocked", "body": "Bridge is not passable", "latitude": 45.0, "longitude": 3.0},
        )
        assert report.status_code == 201
        assert client.get(
            f"/api/workspaces/{workspace_id}/field/{field['id']}/reports"
        ).json()[0]["title"] == "Road blocked"

        queued = client.post(
            f"/api/workspaces/{workspace_id}/offline/queue",
            json={"operation": "create_field_report", "payload": {"title": "Queued note"}},
        )
        assert queued.status_code == 201
        queue = client.get(f"/api/workspaces/{workspace_id}/offline/queue")
        assert queue.status_code == 200
        assert queue.json()[0]["operation"] == "create_field_report"
