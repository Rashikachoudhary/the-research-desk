from app.services.reliability import calculate_reliability
from app.graph.workflow import run_research_workflow
from app.config import Settings
from app.schemas import Exchange, AnalysisPeriod


def test_demo_has_memo_but_no_live_score():
    state = run_research_workflow('AAPL', Exchange.NASDAQ, AnalysisPeriod.THREE_MONTHS, Settings(demo_mode=True, llm_provider='mock'))
    assert len(state['findings']) == 4
    assert state['memo']['executive_summary']
    assert state['reliability'] is None


def test_missing_live_evidence_scores_zero():
    result = calculate_reliability([], False)
    assert result['overall_score'] == 0
    assert len(result['missing_data_penalties']) == 3
