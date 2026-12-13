# Technical Viva Preparation

## 1. What is The Research Desk?

The Research Desk is an AI-powered multi-agent equity research assistant that converts a stock ticker into a structured research memo using market data, financial news, and macroeconomic indicators.

## 2. Why use a multi-agent architecture?

Different agents specialize in different research tasks. This provides modularity, independent execution, separation of concerns, and easier maintenance.

## 3. How many agents are used?

Four agents:

- Market Intelligence Agent
- News and Sentiment Agent
- Macroeconomic Agent
- Synthesis Agent

The Reliability Engine is a separate deterministic service, not an additional agent.

## 4. What does the Market Intelligence Agent do?

It retrieves historical market data and calculates technical indicators such as SMA, RSI, MACD, daily returns, and cumulative returns.

## 5. What does the News and Sentiment Agent do?

It retrieves relevant financial news, removes duplicate articles, and interprets available news sentiment.

## 6. What does the Macroeconomic Agent do?

It analyzes economic indicators such as GDP growth, inflation, real interest rates, and unemployment.

## 7. What does the Synthesis Agent do?

It combines specialist findings into a structured research memo containing an executive summary, positive evidence, negative evidence, risks, limitations, and conclusion.

## 8. Why use LangGraph?

LangGraph provides graph-based orchestration, shared workflow state, execution dependencies, and coordination between independent agents.

## 9. Why use FastAPI?

FastAPI provides Python-based API development, request validation, automatic API documentation, and support for asynchronous and streaming responses.

## 10. Why use React?

React provides component-based user interface development and efficient state-driven dashboard updates.

## 11. What is SSE?

Server-Sent Events provide a one-way stream of updates from the server to the client over an HTTP connection.

The application uses SSE to display actual agent execution progress.

## 12. Why use SSE instead of WebSockets?

The research workflow primarily requires backend-to-frontend progress updates. SSE provides a simpler communication model for this requirement.

## 13. What is the Data Reliability Score?

It is a heuristic score between 0 and 100 that evaluates the quality of available research data.

## 14. What is the reliability formula?

R = 0.30C + 0.25F + 0.25S + 0.10A + 0.10V

Where:

- C = Data Completeness
- F = Data Freshness
- S = Source Quality
- A = Agent Execution
- V = Data Consistency

## 15. Why is completeness assigned the highest weight?

Missing essential information can significantly reduce the usefulness of research. The weights are project-specific design choices and are not statistically calibrated.

## 16. Is reliability the same as prediction accuracy?

No. Reliability evaluates data quality. It does not predict future stock prices or guarantee investment outcomes.

## 17. Why is reliability N/A in demo mode?

Synthetic sample data cannot establish the reliability of real-world financial information.

## 18. What is the role of Gemini?

Gemini provides AI-assisted interpretation and research synthesis using the collected specialist evidence.

## 19. What happens if Gemini fails?

The application supports deterministic fallback processing so that available evidence can still be presented without relying entirely on an external LLM.

## 20. What happens if a data provider fails?

The application reports unavailable information and research limitations. Missing or outdated data can affect the reliability score.

## 21. How are invalid stock tickers handled?

Instrument validation prevents invalid tickers from producing misleading financial research reports.

## 22. How are API keys protected?

Private API keys are stored in backend environment variables and excluded from the public GitHub repository.

## 23. What are the main data sources?

- Yahoo Finance for historical market data.
- GDELT and RSS for financial news.
- World Bank for macroeconomic indicators.
- Gemini for AI-assisted interpretation.

## 24. Does the application predict stock prices?

No. The application focuses on evidence-oriented equity research rather than machine learning-based price prediction.

## 25. What are the limitations?

- External API rate limits and availability.
- Delayed macroeconomic observations.
- Incomplete news coverage.
- Potential LLM inaccuracies.
- Heuristic reliability weights.
- Historical indicators cannot guarantee future market performance.

## 26. What is the future scope?

- Additional financial data providers.
- Additional stock exchanges.
- Improved source verification.
- Portfolio-level research.
- Research report export.
- Historical research comparison.
- Caching and performance improvements.

## 27. What is the planned deployment architecture?

The React frontend will be hosted on Vercel, while the FastAPI and LangGraph backend will be hosted on Render.

The frontend communicates with the backend through HTTP APIs and SSE workflow streams.

## 28. What makes this project different from a basic stock dashboard?

The application combines independent specialist research, AI-assisted synthesis, transparent reliability assessment, and live multi-agent workflow visualization in a single research platform.