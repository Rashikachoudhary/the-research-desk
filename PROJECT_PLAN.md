# Project Plan

## 1. Project Title

The Research Desk — AI-Powered Multi-Agent Equity Research Assistant

## 2. Problem Statement

A multi-agent equity research assistant that converts a stock ticker into a structured research memo. Three agents independently analyze market data, news sentiment, and macroeconomic context. A fourth agent synthesizes their results. The application displays live workflow progress and calculates a separate data reliability score.

## 3. Project Objective

The objective of The Research Desk is to automate financial research by integrating multiple financial data sources, independent specialist agents, and artificial intelligence into a unified research platform.

The system aims to reduce manual research effort while improving research transparency, data-quality assessment, and accessibility.

## 4. Proposed Solution

The proposed solution consists of a four-agent architecture coordinated through LangGraph.

Three specialist agents independently collect and analyze financial information. A fourth Synthesis Agent combines their findings into a structured research memo.

An independent Reliability Engine evaluates the quality of the collected data, while Server-Sent Events provide real-time visibility into the research workflow.

## 5. Project Scope

- Stock ticker-based equity research.
- Indian and US stock market support.
- Stock instrument verification.
- Historical market data analysis.
- Technical indicator calculation.
- Financial news retrieval and sentiment analysis.
- Macroeconomic indicator analysis.
- Multi-agent workflow orchestration.
- Gemini-powered research synthesis.
- Structured research memo generation.
- Independent data reliability assessment.
- Real-time workflow monitoring.
- Interactive financial research dashboard.

## 6. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React and Vite |
| Data Visualization | Recharts |
| Backend | Python and FastAPI |
| Agent Orchestration | LangGraph |
| Large Language Model | Google Gemini |
| Data Processing | Pandas and NumPy |
| Data Validation | Pydantic |
| Market Data | Yahoo Finance |
| News Data | GDELT and RSS |
| Macroeconomic Data | World Bank |
| Real-Time Communication | Server-Sent Events |
| Testing | Pytest |
| Version Control | Git and GitHub |
| Backend Hosting | Render |
| Frontend Hosting | Vercel |

## 7. Functional Requirements

### FR-01: User Input

The application shall accept a stock ticker, exchange, and historical analysis period.

### FR-02: Instrument Validation

The system shall verify the requested stock instrument before initiating financial research.

### FR-03: Market Intelligence

The Market Intelligence Agent shall retrieve historical stock market data and calculate relevant technical indicators.

### FR-04: News and Sentiment Analysis

The News and Sentiment Agent shall retrieve relevant financial news and analyze available sentiment evidence.

### FR-05: Macroeconomic Analysis

The Macroeconomic Agent shall retrieve and analyze relevant country-level economic indicators.

### FR-06: Agent Orchestration

The system shall coordinate independent specialist agents using LangGraph.

### FR-07: Research Synthesis

The Synthesis Agent shall combine specialist findings into a structured research memo.

### FR-08: Data Reliability

The system shall calculate an independent data reliability score using predefined weighted parameters.

### FR-09: Live Workflow Monitoring

The application shall display actual agent execution progress using Server-Sent Events.

### FR-10: Research Visualization

The frontend shall display financial charts, technical indicators, news sentiment, macroeconomic information, research conclusions, and reliability parameters.

### FR-11: Error Handling

The system shall handle invalid stock tickers, unavailable financial data, external API failures, and LLM fallback conditions.

### FR-12: Configurable Operating Modes

The application shall support demo and live data modes with configurable LLM providers.

## 8. Non-Functional Requirements

### Modularity

Each agent and data provider should have a clearly defined responsibility.

### Maintainability

The application should follow a structured and maintainable architecture.

### Performance

Independent research tasks should execute efficiently through coordinated agent orchestration.

### Security

Private API credentials must remain in backend environment variables.

### Reliability

The application should communicate missing, unavailable, and outdated information transparently.

### Usability

The frontend should provide an intuitive and responsive research dashboard.

### Scalability

The architecture should support future integration of additional financial data providers and research capabilities.

### Transparency

Users should be able to observe agent execution progress and understand the factors contributing to the reliability score.

## 9. System Architecture

The application consists of the following architectural components:

1. React frontend.
2. FastAPI backend.
3. Instrument validation layer.
4. LangGraph orchestration layer.
5. Three independent specialist agents.
6. Fourth Synthesis Agent.
7. Independent Reliability Engine.
8. External financial data providers.
9. Gemini LLM integration.
10. SSE-based workflow monitoring.

## 10. Agent Responsibilities

### Market Intelligence Agent

- Historical stock price retrieval.
- Trading volume analysis.
- Daily and cumulative return calculation.
- SMA calculation.
- RSI calculation.
- MACD calculation.
- Market trend interpretation.

### News and Sentiment Agent

- Financial news retrieval.
- Relevant article identification.
- Duplicate article handling.
- News sentiment analysis.
- Evidence-oriented interpretation.

### Macroeconomic Agent

- GDP growth analysis.
- Inflation analysis.
- Real interest rate analysis.
- Unemployment analysis.
- Country-level economic context interpretation.

### Synthesis Agent

- Specialist result aggregation.
- Executive summary generation.
- Positive and negative evidence identification.
- Risk identification.
- Research limitation reporting.
- Evidence-oriented conclusion generation.

## 11. Data Reliability Methodology

The Reliability Engine evaluates five parameters:

| Parameter | Weight |
|---|---:|
| Data Completeness | 30% |
| Data Freshness | 25% |
| Source Quality | 25% |
| Agent Execution | 10% |
| Data Consistency | 10% |

The final reliability score is calculated using:

R = 0.30C + 0.25F + 0.25S + 0.10A + 0.10V

Each parameter is evaluated on a scale from 0 to 100.

The reliability score represents a heuristic assessment of data quality and does not represent investment confidence or prediction accuracy.

Synthetic demo data is not assigned a real-world reliability score.

## 12. Implementation Plan

### Phase 1 — Requirement Analysis and System Design

- Define the problem statement.
- Identify project requirements.
- Design the multi-agent architecture.
- Select the technology stack.
- Identify financial data providers.

### Phase 2 — Application Foundation

- Establish the FastAPI backend.
- Develop the React frontend.
- Configure application environments.
- Establish frontend-backend communication.
- Develop the research dashboard.

### Phase 3 — Financial Data Integration

- Integrate historical market data.
- Integrate financial news providers.
- Integrate macroeconomic data providers.
- Implement stock instrument validation.
- Establish demo and live data modes.

### Phase 4 — Specialist Agent Development

- Develop the Market Intelligence Agent.
- Develop the News and Sentiment Agent.
- Develop the Macroeconomic Agent.
- Implement individual research responsibilities.
- Structure specialist research outputs.

### Phase 5 — Multi-Agent Orchestration

- Integrate LangGraph.
- Define workflow state.
- Establish independent specialist execution.
- Configure agent dependencies.
- Coordinate specialist results.

### Phase 6 — Research Synthesis

- Develop the Synthesis Agent.
- Integrate specialist research findings.
- Implement structured research memo generation.
- Configure Gemini integration.
- Establish deterministic fallback processing.

### Phase 7 — Reliability Engine

- Define reliability assessment parameters.
- Implement weighted reliability calculation.
- Evaluate missing and outdated information.
- Develop reliability score visualization.
- Display individual parameter contributions.

### Phase 8 — Real-Time Workflow Monitoring

- Implement Server-Sent Events.
- Establish backend-to-frontend event streaming.
- Implement individual agent execution states.
- Develop execution-based progress tracking.
- Integrate final research results.

### Phase 9 — Testing and Validation

- Execute backend automated tests.
- Test Indian and US stock instruments.
- Validate invalid ticker handling.
- Verify reliability calculations.
- Test research memo generation.
- Verify live workflow progress.
- Validate frontend-backend communication.

### Phase 10 — Technical Documentation

- Prepare project overview.
- Document system architecture.
- Prepare API configuration instructions.
- Document local installation procedures.
- Prepare testing and security documentation.
- Prepare technical viva reference material.

### Phase 11 — Version Control and Deployment

- Prepare the GitHub repository.
- Verify API credential security.
- Publish source code and documentation.
- Deploy the backend on Render.
- Deploy the frontend on Vercel.
- Configure production environment variables.
- Perform hosted application validation.

## 13. Testing Strategy

The project uses automated backend tests and manual functional testing.

Testing covers:

- Instrument validation.
- Market data retrieval.
- Financial news retrieval.
- Macroeconomic data retrieval.
- Specialist agent execution.
- Research synthesis.
- Reliability calculation.
- Workflow event streaming.
- Invalid input handling.
- Frontend-backend integration.

Production testing will additionally verify hosted API connectivity, environment configuration, and SSE functionality.

## 14. Risks and Mitigation

| Risk | Mitigation Strategy |
|---|---|
| External API rate limits | Request timeout, retry, and fallback handling |
| Invalid stock ticker | Instrument validation |
| Missing financial information | Transparent unavailable-data reporting |
| Outdated information | Data freshness assessment |
| LLM service failure | Deterministic fallback processing |
| LLM-generated inaccuracies | Evidence-oriented synthesis and limitation reporting |
| API credential exposure | Backend environment variables and Git exclusions |
| Deployment connectivity issues | Production API and CORS configuration |

## 15. Expected Deliverables

- Four-agent equity research application.
- FastAPI backend.
- React research dashboard.
- LangGraph orchestration workflow.
- Structured research memo.
- Independent Data Reliability Score.
- Real-time workflow monitoring.
- Gemini API integration.
- Automated backend test suite.
- Complete technical documentation.
- GitHub source code repository.
- Publicly accessible deployed application.

## 16. Project Limitations

- Dependence on external financial data providers.
- Potential API usage limits.
- Delayed macroeconomic observations.
- Incomplete financial news coverage.
- Potential inaccuracies in LLM-generated content.
- Heuristic reliability assessment weights.
- Historical financial indicators cannot guarantee future performance.

## 17. Out of Scope

- Automated stock trading.
- Stock price prediction.
- Portfolio execution.
- Guaranteed investment returns.
- Personalized financial advice.

## 18. Future Scope

- Additional stock exchanges.
- Additional financial data providers.
- Portfolio-level research.
- Research report export.
- Historical research comparison.
- Improved source verification.
- Data caching and performance optimization.
- Advanced financial visualization.

## 19. Success Criteria

The application should successfully convert a valid stock ticker into a structured research memo using three independent specialist agents and a fourth Synthesis Agent.

The system should display actual workflow progress, calculate a transparent and independent data reliability score, handle invalid instruments appropriately, and communicate research limitations clearly.

## 20. Conclusion

The Research Desk combines multi-agent artificial intelligence, financial data analysis, real-time workflow monitoring, and transparent data-quality assessment into a unified equity research platform.

The project demonstrates the practical application of agentic AI and modern web development technologies to automate structured financial research.