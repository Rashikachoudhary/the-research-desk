import json
from fastapi.testclient import TestClient
from app.main import app


def test_stream(monkeypatch):
    from app import main
    monkeypatch.setattr(main.settings, 'demo_mode', True)
    monkeypatch.setattr(main.settings, 'llm_provider', 'mock')
    response = TestClient(app).post('/api/v1/research/stream', json={'ticker':'RELIANCE','exchange':'NSE','period':'1y'})
    assert response.status_code == 200
    events = [json.loads(line[6:]) for line in response.text.splitlines() if line.startswith('data: ')]
    assert events[-1]['type'] == 'result'
    assert len(events[-1]['report']['agents']) == 5
    for agent in events[-1]['report']['agents']:
        assert any(e.get('agent') == agent['agent_name'] and e.get('status') == agent['status'] for e in events)
    assert any(e.get('status') == 'running' for e in events)
