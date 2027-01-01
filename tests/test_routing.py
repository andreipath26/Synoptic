from fastapi.testclient import TestClient

from app.main import app
from app.services.geocoding import geocode
from app.services.routing import fetch_route, normalize_waypoints


class FakeResponse:
    status_code = 200

    def json(self):
        return {
            "code": "Ok",
            "routes": [{
                "distance": 1234,
                "duration": 300,
                "geometry": {"type": "LineString", "coordinates": [[44.36, 33.30], [44.37, 33.31]]},
                "legs": [{"steps": []}],
            }],
        }


def test_routing_adapter_normalizes_and_preserves_geojson():
    assert normalize_waypoints([[33.3, 44.36], [33.31, 44.37]]) == [(33.3, 44.36), (33.31, 44.37)]
    result = fetch_route([[33.3, 44.36], [33.31, 44.37]], request_get=lambda *args, **kwargs: FakeResponse())
    assert result["routes"][0]["distance_m"] == 1234
    assert result["routes"][0]["geometry"]["type"] == "LineString"


def test_geocoder_candidates_are_explicit_and_unverified():
    class Response:
        status_code = 200

        def json(self):
            return [{"display_name": "Test place", "lat": "33.3", "lon": "44.3", "importance": 0.4}]

    result = geocode("Test place", request_get=lambda *args, **kwargs: Response())
    assert result[0]["latitude"] == 33.3
    assert result[0]["verified"] is False


def test_route_plan_persists_geometry_and_awareness(monkeypatch):
    monkeypatch.setattr("app.main.fetch_route", lambda *args, **kwargs: {
        "provider": "test-router",
        "backend_url": "https://router.example",
        "profile": kwargs.get("profile", "driving"),
        "waypoints": [{"latitude": 33.3, "longitude": 44.36}, {"latitude": 33.31, "longitude": 44.37}],
        "routes": [{"index": 0, "distance_m": 1234, "duration_s": 300, "geometry": {"type": "LineString", "coordinates": [[44.36, 33.3], [44.37, 33.31]]}, "legs": []}],
    })
    with TestClient(app) as client:
        workspace = client.post("/api/workspaces", json={"name": "Routing"}).json()
        planned = client.post(
            f"/api/workspaces/{workspace['id']}/routes/plan",
            json={"name": "Relief route", "waypoints": [[33.3, 44.36], [33.31, 44.37]], "profile": "driving"},
        )
        assert planned.status_code == 201, planned.text
        route = planned.json()
        assert route["route"]["routes"][0]["distance_m"] == 1234
        stored = client.get(f"/api/workspaces/{workspace['id']}/routes/{route['id']}")
        assert stored.status_code == 200
        assert stored.json()["route"]["provider"] == "test-router"
        awareness = client.get(f"/api/workspaces/{workspace['id']}/routes/{route['id']}/awareness")
        assert awareness.status_code == 200
