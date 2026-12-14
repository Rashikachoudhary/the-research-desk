"""Focused tests for Milestone 3: Specialist Agents, LLM Abstraction, and LangGraph Workflow."""

from unittest.mock import MagicMock, patch
from fastapi.testclient import TestClient

from app.agents.macro_agent import run_macro_agent
from app.agents.market_agent import run_market_agent
from app.agents.news_agent import NewsSentimentLLMOutput, run_news_agent
from app.config import Settings
from app.graph.workflow import run_research_workflow
from app.main import app
from app.providers.macro import fetch_macro_data
from app.providers.market import fetch_market_data
from app.providers.news import fetch_news_data
from app.schemas import AgentStatus, AnalysisPeriod, DataFreshness, Exchange
from app.services.llm import LLMClient

client = TestClient(app)


def test_langgraph_complete_workflow_demo_mode() -> None:
    state = run_research_workflow("RELIANCE", Exchange.NSE, AnalysisPeriod.ONE_YEAR)
    assert state["workflow_status"] == "partial"
    assert state["normalized_ticker"] == "RELIANCE.NS"
    findings = state["findings"]
    assert len(findings) == 5
    assert all(f["status"] == AgentStatus.COMPLETED.value for f in findings if f["agent_name"] != "Company Profile Agent")
    assert state["company_profile"]["status"] == "skipped"


def test_langgraph_partial_failure_does_not_crash() -> None:
    with patch("app.graph.workflow.fetch_market_data", side_effect=RuntimeError("Boom")):
        state = run_research_workflow("TCS", Exchange.NSE, AnalysisPeriod.THREE_MONTHS)

    assert state["workflow_status"] == "partial"
    statuses = {f["agent_name"]: f["status"] for f in state["findings"]}
    assert statuses["Market Data Agent"] == AgentStatus.FAILED.value
    assert statuses["News & Sentiment Agent"] == AgentStatus.COMPLETED.value
    assert statuses["Macroeconomic Agent"] == AgentStatus.COMPLETED.value


def test_langgraph_feature_flags_skip_agents() -> None:
    cfg = Settings(
        demo_mode=True,
        enable_macro_agent=False,
    )
    state = run_research_workflow("AAPL", Exchange.NASDAQ, AnalysisPeriod.SIX_MONTHS, settings=cfg)
    statuses = {f["agent_name"]: f["status"] for f in state["findings"]}
    assert statuses["Macroeconomic Agent"] == AgentStatus.SKIPPED.value


def test_individual_agents_handle_missing_data() -> None:
    m_res = fetch_market_data("RELIANCE", Exchange.NSE, AnalysisPeriod.THREE_MONTHS, demo_mode=True)
    m_res.error = "Simulated missing market data"
    m_res.indicators = None
    assert run_market_agent(m_res).status == AgentStatus.FAILED

