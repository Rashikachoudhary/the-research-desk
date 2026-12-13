"""FastAPI entrypoint for The Research Desk."""

from uuid import uuid4
import json
from queue import Queue, Empty
from threading import Thread
from fastapi.responses import StreamingResponse
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.graph.workflow import run_research_workflow
from app.schemas import (
    AgentExecutionSummary,
    AgentStatus,
    DataFreshness,
    HealthResponse,
    ResearchRequest,
    ResearchResponse,
    normalize_ticker,
)

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Multi-Agent AI Investment Research and Decision Support System",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "https://the-research-desk-sand.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", response_model=HealthResponse, tags=["system"])
def health_check() -> HealthResponse:
    """Return service health, active configuration mode, and feature flags."""
    return HealthResponse(
        app_name=settings.app_name,
        version=settings.app_version,
        demo_mode=settings.demo_mode,
        llm_provider=settings.llm_provider,
        feature_flags={
            "ENABLE_PEER_COMPARISON": settings.enable_peer_comparison,
            "ENABLE_PDF_EXPORT": settings.enable_pdf_export,
            "ENABLE_WATCHLIST": settings.enable_watchlist,
            "ENABLE_RISK_ALERTS": settings.enable_risk_alerts,
            "ENABLE_MACRO_AGENT": settings.enable_macro_agent,
        },
    )


@app.post("/api/v1/research", response_model=ResearchResponse, tags=["research"])
def run_research(payload: ResearchRequest) -> ResearchResponse:
    return _research(payload)


def _research(payload, on_progress=None):
    norm_ticker = normalize_ticker(payload.ticker, payload.exchange)

    final_state = run_research_workflow(
        ticker=payload.ticker,
        exchange=payload.exchange,
        period=payload.period,
        settings=settings,
        on_progress=on_progress,
    )

    agents: list[AgentExecutionSummary] = []

    for f in final_state.get("findings", []):
        key_findings = f.get("key_findings") or []

        summary_text = (
            " ".join(key_findings[:2])
            if key_findings
            else f.get("confidence_explanation", "")
        )

        agents.append(
            AgentExecutionSummary(
                agent_name=f["agent_name"],
                status=AgentStatus(f["status"]),
                data_freshness=DataFreshness(
                    f.get(
                        "data_freshness",
                        DataFreshness.UNAVAILABLE.value
                    )
                ),
                retrieved_at=f.get("retrieved_at"),
                summary=summary_text,
                error=f.get("error"),
                data={
                    **(f.get("raw_data") or {}),
                    "finding": f,
                },
            )
        )

    return ResearchResponse(
        run_id=str(uuid4()),
        original_ticker=payload.ticker,
        normalized_ticker=norm_ticker,
        exchange=payload.exchange,
        period=payload.period,
        demo_mode=settings.demo_mode,
        llm_provider=settings.llm_provider,
        llm_model=settings.llm_model or "mock-deterministic",
        agents=agents,
        memo=final_state.get("memo"),
        reliability=final_state.get("reliability"),
        memo_summary=final_state.get("memo_summary", ""),
        instrument_status=final_state.get(
            "instrument_status",
            "UNVERIFIED"
        ),
        instrument_message=final_state.get(
            "instrument_message",
            ""
        ),
    )


@app.post("/api/v1/research/stream", tags=["research"])
def stream_research(payload: ResearchRequest):
    events = Queue()

    def emit(name, status):
        events.put({
            "type": "progress",
            "agent": name,
            "status": status
        })

    def worker():
        try:
            result = _research(payload, on_progress=emit)

            events.put({
                "type": "result",
                "report": result.model_dump(mode="json")
            })

        except Exception:
            events.put({
                "type": "error",
                "message": "Research workflow failed. Check backend logs."
            })

            import logging

            logging.getLogger(__name__).exception(
                "Research workflow failed"
            )

        finally:
            events.put(None)

    def generate():
        yield ": connected\n\n"

        Thread(target=worker, daemon=True).start()

        while True:
            try:
                event = events.get(timeout=10)

            except Empty:
                yield ": heartbeat\n\n"
                continue

            if event is None:
                break

            yield "data: " + json.dumps(event) + "\n\n"

    return StreamingResponse(
        generate(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no"
        }
    )