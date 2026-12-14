# THE RESEARCH DESK
### Multi-Agent AI Investment Research and Decision Support System

> **Disclaimer:** The Research Desk is an educational research and decision-support platform built for a B.Tech Computer Science project. It is **NOT** an automated trading platform, does **NOT** execute trades, and does **NOT** provide personalized financial advice.

---

## 1. Overview
**The Research Desk** accepts a stock ticker (e.g., `RELIANCE`, `TCS`, `AAPL`), exchange (`NSE`, `NASDAQ`, `NYSE`), and analysis period (`3mo`, `6mo`, `1y`, `2y`, `5y`), then orchestrates five specialized agents via **LangGraph** to gather and analyze market, news, fundamental, macroeconomic, and classical ML direction signals.

## 2. Implemented Features
- **5-Agent LangGraph Workflow (`backend/app/graph/workflow.py`):**
  1. **Market Data Agent:** Deterministic returns, SMA-20/50, RSI-14, MACD(12,26,9), and 20-day annualized volatility.
  2. **News & Sentiment Agent:** GDELT Doc 2.0 + RSS retrieval with URL/date validation, deduplication, and LLM or deterministic keyword sentiment classification.
  3. **Fundamental Research Agent:** Revenue, growth, margins, debt, cash, cash flows, and P/E & P/B ratios from `yfinance` (missing fields explicitly marked unavailable).
  4. **Macroeconomic Agent:** World Bank API v2 indicators (`IND` for NSE, `USA` for NASDAQ/NYSE) with observation dates and lag awareness.
  5. **ML Prediction Agent:** Classical supervised 3-class (`BULLISH`, `NEUTRAL`, `BEARISH`) 5-trading-day forward-return classifier using `scikit-learn` and `joblib`.
- **LLM Abstraction (`mock`, `gemini`, `openrouter`):** Pydantic-validated structured outputs with bounded retries and deterministic fallback.
- **API Endpoints:** `GET /health` and `POST /api/v1/research`.
- **Frontend (`frontend/`):** React 18 + Vite dashboard shell with ticker/exchange/period form, API status badge, and agent execution display.

## 3. Demo Mode vs. Live Mode
- **Demo Mode (`DEMO_MODE=true`, `LLM_PROVIDER=mock`):** Uses deterministic offline fixtures labeled `sample` and runs without any API keys.
- **Live Mode (`DEMO_MODE=false`):** Queries `yfinance`, GDELT/RSS, and World Bank APIs. Failed live providers return `unavailable` or `failed` status without silently substituting demo data.

## 4. Tech Stack
- **Frontend:** React 18, Vite, Recharts, lucide-react
- **Backend:** Python 3.12, FastAPI, Pydantic, Uvicorn
- **Orchestration:** LangGraph
- **ML:** pandas, NumPy, scikit-learn, joblib
- **Data:** yfinance, GDELT Doc 2.0, RSS, World Bank API
- **Testing:** pytest, FastAPI TestClient

## 5. Quick Start
See [SETUP.md](SETUP.md) for macOS, Linux, and Windows setup instructions.

## 6. Testing
```bash
backend/.venv/bin/pytest -c backend/pyproject.toml backend/tests -v
```
See [TESTING.md](TESTING.md) for full details.

## 7. Known Limitations
- Reliability score calculation (`ReliabilityBreakdown` schema exists), SQLite report persistence, PDF export, watchlists, peer comparison, and risk alerts are **not implemented** in this release.
- Short analysis periods (`3mo` ≈ 63 trading days) cannot satisfy the 120-row minimum for ML training and return `ML Prediction Agent` as `unavailable`.
- External free-tier APIs (`yfinance`, GDELT, World Bank) may experience rate limits or publication lag.

## 8. Repository Structure
```text
├── backend/
│   ├── app/
│   │   ├── agents/       # 5 specialist agents + AgentFinding schema
│   │   ├── graph/        # LangGraph StateGraph workflow
│   │   ├── ml/           # Features, labels, train, evaluate, predict, model_store
│   │   ├── providers/    # Market, News, Fundamentals, Macro providers
│   │   ├── services/     # LLMClient (mock, gemini, openrouter)
│   │   ├── config.py     # Pydantic Settings
│   │   ├── main.py       # FastAPI app (/health, /api/v1/research)
│   │   └── schemas.py    # Shared API & status schemas
│   ├── tests/            # 34 offline pytest tests
│   └── requirements.txt
├── frontend/             # React 18 + Vite UI
└── docs/                 # Evidence & screenshots directories
```
## Use-Case Task

### Company-Profile Agent for Normalized Sector and Business Data

The objective of this use case is to extend The Research Desk, an existing multi-agent equity research assistant, by introducing a Company Profile Agent that retrieves, validates, and normalizes company-specific business information.

The agent is responsible for:

- Retrieving sector, industry, and business description using Yahoo Finance.
- Validating and normalizing provider responses.
- Handling missing, partial, malformed, and unavailable company information.
- Integrating the new agent into the existing LangGraph workflow.
- Providing company context to the Synthesis Agent without fabricating missing information.
- Maintaining backward compatibility with existing API response fields.
- Displaying company information and agent execution progress on the frontend.
- Preserving the existing financial data reliability calculation.

## Implementation

### 1. Company Profile Data Retrieval

A dedicated company profile provider was implemented using the Yahoo Finance Python library. It retrieves company metadata for the validated stock ticker.

The retrieved fields are mapped as follows:

| Provider Field | Normalized Field |
|---|---|
| sector | sector |
| industry | industry |
| longBusinessSummary | business_description |

### 2. Data Validation and Normalization

Pydantic schemas and Python validation logic are used to maintain a consistent company profile structure.

The implementation removes unnecessary whitespace, validates field types, rejects invalid placeholder values, and preserves valid information when other fields are missing.

Missing information is represented explicitly instead of generating artificial company details.

### 3. Company Profile Agent

A dedicated Company Profile Agent was implemented to retrieve and process company information independently of the LLM.

The agent supports the following profile statuses:

- Complete
- Partial
- Unavailable
- Failed
- Skipped

Provider failures are handled without unnecessarily terminating the entire research workflow.

### 4. LangGraph Workflow Integration

The existing multi-agent workflow was extended from four agents to five agents.

The Market, News, Macro, and Company Profile agents execute as parallel specialist nodes. Their outputs are stored in separate shared-state fields and subsequently passed to the aggregation and synthesis stage.

Separate state fields prevent conflicting writes during parallel execution.

### 5. Synthesis Agent Integration

The Synthesis Agent receives company profile information as descriptive business context.

The LLM prompt distinguishes company context from financial evidence and instructs the model not to infer missing profile information.

If the LLM fails, the existing deterministic fallback mechanism continues to generate a structured research memo using available financial findings.

### 6. Reliability Score Preservation

The existing reliability score calculation remains based on the Market, News, and Macro agents.

Company profile information is treated as descriptive context rather than financial evidence. This preserves the original reliability methodology and avoids artificially increasing the reliability score.

### 7. Backend and API Integration

The FastAPI backend was extended to include company profile information in the research response while preserving existing response fields.

Server-Sent Events (SSE) provide live execution progress for the additional agent.

A configuration flag, `ENABLE_COMPANY_PROFILE_AGENT`, controls whether the agent is enabled.

### 8. Frontend Integration

The React frontend was updated to display:

- Five-agent workflow execution progress.
- Company sector and industry.
- Business description.
- Company profile availability status.
- Missing or unavailable information without misleading the user.

### 9. Modified and Added Files

| File | Purpose |
|---|---|
| backend/app/providers/company_profile.py | Company metadata retrieval |
| backend/app/agents/company_profile_agent.py | Profile validation and normalization |
| backend/app/agents/synthesis_agent.py | Company context integration |
| backend/app/graph/workflow.py | Parallel agent orchestration |
| backend/app/schemas.py | Company profile data models |
| backend/app/config.py | Feature configuration |
| backend/app/main.py | API and execution progress integration |
| frontend/src/App.jsx | Company profile UI |
| backend/tests/test_company_profile.py | Automated profile testing |
| .env.example | Feature flag documentation |
| COMPANY_PROFILE.md | Detailed implementation documentation |

### 10. Testing and Validation

Deterministic automated tests were implemented for complete, partial, missing, malformed, and failed provider responses, concurrent profile processing, API responses, and SSE integration.

Testing results:

- Backend automated tests: 38 out of 38 passed in demo/mock configuration.
- Frontend production build: Successful.
- Existing financial reliability methodology: Preserved.
- Company Profile Agent: Integrated into the research workflow.

The existing application uses SSE rather than WebSockets. Live external-provider availability remains dependent on the respective services.

### 11. Implementation Outcome

The Company Profile Agent extends The Research Desk with structured company-specific business context while preserving its existing financial analysis capabilities, fault-tolerance mechanisms, and reliability methodology.

The implementation improves the completeness of equity research reports without fabricating unavailable company information.