from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch
import pytest
from app.agents.company_profile_agent import run_company_profile_agent
from app.schemas import CompanyProfile

TARGET = 'app.agents.company_profile_agent.fetch_company_profile'

@pytest.mark.parametrize('raw,expected', [
    ({'sector':' Technology  ', 'industry':'Hardware', 'longBusinessSummary':'Makes\n devices'}, 'complete'),
    ({'sector':'Energy', 'industry':42}, 'partial'),
    ({'sector':'unknown'}, 'unavailable'),
    ([], 'failed'),
    ({'symbol':'WRONG','sector':'Energy'}, 'failed'),
])
def test_profile_cases(raw, expected):
    with patch(TARGET, return_value=raw):
        finding, profile = run_company_profile_agent('AAPL')
    assert profile.status == expected
    assert CompanyProfile.model_validate(profile.model_dump()) == profile
    if expected == 'complete':
        assert profile.sector == 'Technology'
        assert profile.business_description == 'Makes devices'
    if expected == 'partial':
        assert profile.industry is None
        assert 'industry: malformed' in profile.issues


def test_error_and_demo():
    with patch(TARGET, side_effect=RuntimeError('SECRET')) as provider:
        finding, profile = run_company_profile_agent('AAPL')
        assert profile.status == 'failed'
        assert 'SECRET' not in str(finding.model_dump())
        run_company_profile_agent('AAPL', demo_mode=True)
        run_company_profile_agent('AAPL', enabled=False)
        assert provider.call_count == 1


def test_concurrent_profiles():
    with patch(TARGET, side_effect=lambda symbol: {'symbol':symbol,'sector':symbol}):
        with ThreadPoolExecutor(max_workers=4) as pool:
            results = list(pool.map(run_company_profile_agent, ['AAPL','TCS.NS','MSFT','IBM']))
    assert [p.sector for _,p in results] == ['AAPL','TCS.NS','MSFT','IBM']


def test_api_and_stream_profile(monkeypatch):
    import json
    from fastapi.testclient import TestClient
    from app import main
    monkeypatch.setattr(main.settings, 'demo_mode', True)
    monkeypatch.setattr(main.settings, 'llm_provider', 'mock')
    client = TestClient(main.app)
    payload = {'ticker':'AAPL','exchange':'NASDAQ','period':'1y'}
    response = client.post('/api/v1/research', json=payload)
    assert response.status_code == 200
    assert response.json()['company_profile']['status'] == 'skipped'
    stream = client.post('/api/v1/research/stream', json=payload)
    events = [json.loads(line[6:]) for line in stream.text.splitlines() if line.startswith('data: ')]
    assert events[-1]['report']['company_profile']['ticker'] == 'AAPL'
    assert any(e.get('agent') == 'Company Profile Agent' and e.get('status') == 'skipped' for e in events)
    assert client.post('/api/v1/research', json={**payload,'ticker':'x'*21}).status_code == 422
