"""LangGraph multi-agent research workflow with parallel specialist execution."""

from __future__ import annotations

from typing import Any, Optional, TypedDict, Callable

from langgraph.graph import END, START, StateGraph

from app.agents.company_profile_agent import run_company_profile_agent, NAME
from app.agents.macro_agent import run_macro_agent
from app.agents.market_agent import run_market_agent
from app.agents.news_agent import run_news_agent
from app.agents.schemas import AgentFinding
from app.agents.synthesis_agent import run_synthesis_agent
from app.services.reliability import calculate_reliability
from app.config import Settings, get_settings
from app.providers.macro import fetch_macro_data
from app.providers.market import fetch_market_data
from app.providers.instrument import VALIDATED, UNVERIFIED, validate_instrument
from app.providers.news import fetch_news_data
from app.schemas import AgentStatus, AnalysisPeriod, Exchange, normalize_ticker


class ResearchGraphState(TypedDict, total=False):
    """Explicit shared state for the LangGraph research workflow."""

    ticker: str
    normalized_ticker: str
    exchange: Exchange
    period: AnalysisPeriod
    demo_mode: bool
    enable_macro_agent: bool

    profile_finding: dict[str, Any]
    company_profile: dict[str, Any]
    market_finding: dict[str, Any]
    news_finding: dict[str, Any]
    macro_finding: dict[str, Any]

    settings: Settings
    on_progress: Callable | None
    memo: dict[str, Any] | None
    reliability: dict[str, Any] | None
    findings: list[dict[str, Any]]
    workflow_status: str
    memo_summary: str
    instrument_status: str
    instrument_message: str


def _init_node(state: ResearchGraphState) -> dict[str, Any]:
    return {
        "normalized_ticker": normalize_ticker(state["ticker"], state["exchange"]),
        "workflow_status": "running",
    }


def _market_node(state: ResearchGraphState) -> dict[str, Any]:
    try:
        data = fetch_market_data(
            state["ticker"],
            state["exchange"],
            state["period"],
            demo_mode=state.get("demo_mode", True),
        )
        finding = run_market_agent(data)
    except Exception as exc:
        finding = AgentFinding(
            agent_name="Market Data Agent",
            status=AgentStatus.FAILED,
            error=f"Unhandled agent error: {exc}",
        )
    return {"market_finding": finding.model_dump()}


def _news_node(state: ResearchGraphState) -> dict[str, Any]:
    try:
        data = fetch_news_data(
            state["ticker"],
            state["exchange"],
            demo_mode=state.get("demo_mode", True),
        )
        finding = run_news_agent(data)
    except Exception as exc:
        finding = AgentFinding(
            agent_name="News & Sentiment Agent",
            status=AgentStatus.FAILED,
            error=f"Unhandled agent error: {exc}",
        )
    return {"news_finding": finding.model_dump()}


def _macro_node(state: ResearchGraphState) -> dict[str, Any]:
    if not state.get("enable_macro_agent", True):
        finding = AgentFinding(
            agent_name="Macroeconomic Agent",
            status=AgentStatus.SKIPPED,
            confidence_explanation="Disabled by ENABLE_MACRO_AGENT=false.",
        )
        return {"macro_finding": finding.model_dump()}

    try:
        data = fetch_macro_data(
            state["exchange"],
            demo_mode=state.get("demo_mode", True),
        )
        finding = run_macro_agent(data)
    except Exception as exc:
        finding = AgentFinding(
            agent_name="Macroeconomic Agent",
            status=AgentStatus.FAILED,
            error=f"Unhandled agent error: {exc}",
        )
    return {"macro_finding": finding.model_dump()}


def _profile_node(state):
    finding, profile = run_company_profile_agent(state["normalized_ticker"], state["demo_mode"], state["settings"].enable_company_profile_agent)
    return {"profile_finding": finding.model_dump(), "company_profile": profile.model_dump(mode="json")}


def _aggregate_node(state: ResearchGraphState) -> dict[str, Any]:
    ordered = [
        state.get("market_finding"),
        state.get("news_finding"),
        state.get("macro_finding"),
    ]
    findings = [f for f in ordered if f is not None]
    completed = sum(1 for f in findings if f.get("status") == AgentStatus.COMPLETED.value)
    reliability = calculate_reliability(findings, state["demo_mode"])
    try:
        synthesis, research_memo = run_synthesis_agent(findings, state["normalized_ticker"], state["demo_mode"], state["settings"], company_profile=state.get("company_profile"))
    except Exception:
        synthesis = AgentFinding(agent_name="Synthesis Agent", status=AgentStatus.FAILED, error="Synthesis failed.")
        research_memo = None
    if state.get("profile_finding"):
        findings.append(state["profile_finding"])
    findings.append(synthesis.model_dump())
    completed = sum(f["status"] == AgentStatus.COMPLETED.value for f in findings)
    status = "completed" if completed == len(findings) else ("partial" if completed else "failed")

    norm_ticker = state.get("normalized_ticker", state["ticker"])
    memo = (
        f"LangGraph research workflow {status} for {norm_ticker} "
        f"({state['exchange'].value}, {state['period'].value}): "
        f"{completed}/{len(findings)} agents completed."
    )
    return {
        "findings": findings,
        "memo": research_memo,
        "reliability": reliability,
        "workflow_status": status,
        "memo_summary": memo,
    }


def _tracked(node, name, finding_key):
    def execute(state):
        emit = state.get("on_progress")
        if emit:
            emit(name, "running")
        try:
            result = node(state)
        except Exception:
            if emit:
                emit(name, "failed")
            raise
        finding = result["findings"][-1] if finding_key == "findings" else result[finding_key]
        if emit:
            emit(name, finding["status"])
        return result
    return execute


def build_research_graph():
    """Compile the parallel multi-agent LangGraph StateGraph."""
    graph = StateGraph(ResearchGraphState)
    graph.add_node("init_research", _init_node)
    graph.add_node("market_agent", _tracked(_market_node, "Market Data Agent", "market_finding"))
    graph.add_node("news_agent", _tracked(_news_node, "News & Sentiment Agent", "news_finding"))
    graph.add_node("macro_agent", _tracked(_macro_node, "Macroeconomic Agent", "macro_finding"))
    graph.add_node("company_profile_agent", _tracked(_profile_node, NAME, "profile_finding"))
    graph.add_node("aggregate_results", _tracked(_aggregate_node, "Synthesis Agent", "findings"))

    graph.add_edge(START, "init_research")
    # Parallel fan-out to all 3 specialist agents
    graph.add_edge("init_research", "market_agent")
    graph.add_edge("init_research", "news_agent")
    graph.add_edge("init_research", "macro_agent")

    graph.add_edge("init_research", "company_profile_agent")

    # Fan-in to aggregation
    graph.add_edge(["market_agent", "news_agent", "macro_agent", "company_profile_agent"], "aggregate_results")
    graph.add_edge("aggregate_results", END)

    return graph.compile()


def run_research_workflow(
    ticker: str,
    exchange: Exchange,
    period: AnalysisPeriod,
    settings: Optional[Settings] = None,
    on_progress: Callable | None = None,
) -> ResearchGraphState:
    """Execute the compiled LangGraph workflow and return final shared state."""
    cfg = settings or get_settings()

    # Demo mode uses synthetic data and must never imply live verification.
    if cfg.demo_mode:
        instrument_result = {
            "status": UNVERIFIED,
            "message": (
                "Demo mode: instrument listing is unverified. "
                "Research uses synthetic sample data."
            ),
        }
    else:
        instrument_result = validate_instrument(ticker, exchange)

    instrument_status = instrument_result.get("status", UNVERIFIED)
    instrument_message = instrument_result.get(
        "message", "Instrument listing could not be verified."
    )

    # Never run research agents against an unverified live instrument.
    if not cfg.demo_mode and instrument_status != VALIDATED:
        skipped_findings = [
            AgentFinding(
                agent_name=name,
                status=AgentStatus.SKIPPED,
                confidence_explanation=instrument_message,
            ).model_dump()
            for name in [
                "Market Data Agent",
                "News & Sentiment Agent",
                "Macroeconomic Agent",
                NAME,
                "Synthesis Agent",
            ]
        ]

        if on_progress:
            for finding in skipped_findings:
                on_progress(finding["agent_name"], "skipped")
        normalized = normalize_ticker(ticker, exchange)
        return {
            "ticker": ticker,
            "normalized_ticker": normalized,
            "exchange": exchange,
            "period": period,
            "demo_mode": False,
            "findings": skipped_findings,
            "company_profile": {"ticker": normalized, "status": "skipped", "issues": ["Instrument not verified."]},
            "workflow_status": "blocked",
            "memo_summary": (
                f"Research blocked for {normalized}: {instrument_message}"
            ),
            "instrument_status": instrument_status,
            "instrument_message": instrument_message,
        }

    compiled = build_research_graph()
    initial_state: ResearchGraphState = {
        "ticker": ticker,
        "exchange": exchange,
        "period": period,
        "demo_mode": cfg.demo_mode,
        "enable_macro_agent": cfg.enable_macro_agent,
        "settings": cfg,
        "on_progress": on_progress,
        "instrument_status": instrument_status,
        "instrument_message": instrument_message,
    }
    return compiled.invoke(initial_state)
