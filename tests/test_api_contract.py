from fastapi.testclient import TestClient

from app.main import app


def test_openapi_contract_exposes_required_phase_zero_surfaces() -> None:
    with TestClient(app) as client:
        schema = client.get('/openapi.json').json()
    paths = schema['paths']
    required = {
        '/health',
        '/api/workspaces',
        '/api/workspaces/{workspace_id}/items',
        '/api/workspaces/{workspace_id}/search',
        '/api/workspaces/{workspace_id}/sources/health',
        '/api/workspaces/{workspace_id}/evidence/{evidence_id}/locations',
        '/api/workspaces/{workspace_id}/research/packet',
        '/api/workspaces/{workspace_id}/routes/plan',
    }
    assert required.issubset(paths)
    assert 'get' in paths['/health']
    assert 'post' in paths['/api/workspaces/{workspace_id}/routes/plan']


def test_contract_returns_consistent_client_errors() -> None:
    with TestClient(app) as client:
        assert client.get('/api/workspaces/not-an-integer/items').status_code == 422
        assert client.get('/api/workspaces/999999/items').status_code == 404
        assert client.get('/api/workspaces/999999/search', params={'q': 'test'}).status_code == 404
