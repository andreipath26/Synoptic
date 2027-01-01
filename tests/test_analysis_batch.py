from fastapi.testclient import TestClient

from app.main import app


def test_search_location_change_points_relations_and_cited_report() -> None:
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Analysis batch"}).json()
        wid = workspace["id"]
        source = client.post(f"/api/workspaces/{wid}/sources", json={"name": "Feed", "url": "https://example.test/analysis"}).json()
        from app.db import execute
        first = execute("INSERT INTO items(workspace_id, source_id, title, url, summary, content_hash, collected_at) VALUES (?, ?, ?, ?, ?, ?, ?)", (wid, source["id"], "Flood report", "https://example.test/1", "Flood warning", "analysis-a", "2027-01-01 10:00:00"))
        second = execute("INSERT INTO items(workspace_id, source_id, title, url, summary, content_hash, collected_at) VALUES (?, ?, ?, ?, ?, ?, ?)", (wid, source["id"], "Flood update", "https://example.test/2", "Flood update", "analysis-b", "2027-01-01 11:00:00"))
        execute("INSERT INTO item_search(rowid, title, summary, matched_topics, language, country, region) VALUES (?, ?, ?, ?, ?, ?, ?)", (first, "Flood report", "Flood warning", "flood", "en", "IQ", "Iraq"))
        execute("INSERT INTO item_search(rowid, title, summary, matched_topics, language, country, region) VALUES (?, ?, ?, ?, ?, ?, ?)", (second, "Flood update", "Flood update", "flood", "en", "IQ", "Iraq"))
        location = client.post(f"/api/workspaces/{wid}/geospatial/locations", json={"label": "Baghdad", "latitude": 33.3152, "longitude": 44.3661}).json()
        client.post(f"/api/workspaces/{wid}/geospatial/items/{first}/link", json={"location_id": location["id"]})
        search = client.get(f"/api/workspaces/{wid}/search", params={"q": "\"Flood report\"", "latitude": 33.3152, "longitude": 44.3661, "radius_km": 5})
        assert search.status_code == 200 and len(search.json()) == 1
        relation = client.post(f"/api/workspaces/{wid}/items/{second}/relations", json={"related_item_id": first, "relation_type": "supersedes"})
        assert relation.status_code == 201
        assert client.get(f"/api/workspaces/{wid}/items/{second}/relations").json()[0]["relation_type"] == "supersedes"
        report = client.get(f"/api/workspaces/{wid}/research/report", params={"q": "flood"})
        assert report.status_code == 200 and report.json()["citations"]
        series = client.get(f"/api/workspaces/{wid}/analysis/time-series", params={"bucket": "hour"}).json()
        assert "delta" in series[0] and "change_point" in series[0]
