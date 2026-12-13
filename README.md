# The Research Desk

## Project Overview

The Research Desk is an AI-powered multi-agent equity research assistant that converts a stock ticker into a structured research memo by combining market data, news sentiment, and macroeconomic analysis.

The system uses four specialized agents orchestrated through LangGraph. Three agents independently analyze different financial data sources, while a fourth Synthesis Agent combines their findings into a structured research report.

The application also provides real-time workflow progress and an independent Data Reliability Score to help users understand the quality of the underlying research data.

## Problem Statement

Financial research requires collecting and analyzing information from multiple sources, including historical stock prices, financial news, and economic indicators. Performing these tasks manually is time-consuming and can lead to incomplete or inconsistent analysis.

The Research Desk addresses this challenge by automating the research workflow through a coordinated multi-agent architecture.

## Key Features

- Stock ticker-based equity research.
- Indian and US stock market support.
- Stock instrument verification.
- Historical market data analysis.
- Technical indicators including SMA, RSI, and MACD.
- Financial news retrieval and sentiment analysis.
- Macroeconomic indicator analysis.
- Gemini-powered research synthesis with deterministic fallback.
- Structured research memo generation.
- Independent Data Reliability Score.
- Real-time agent execution progress using Server-Sent Events.
- Demo and live data modes.
- Interactive dark-themed research dashboard.
- Error handling and invalid ticker validation.

## Multi-Agent Architecture

### 1. Market Intelligence Agent

Retrieves historical stock market data and calculates technical indicators such as moving averages, daily returns, cumulative returns, RSI, and MACD.

### 2. News and Sentiment Agent

Retrieves relevant financial news, removes duplicate articles, and analyzes the overall sentiment of available news evidence.

### 3. Macroeconomic Agent

Analyzes country-level economic indicators such as GDP growth, inflation, real interest rates, and unemployment.

### 4. Synthesis Agent

Combines the outputs of the three specialist agents and generates a structured research memo containing:

- Executive summary
- Positive evidence
- Negative evidence
- Risks
- Limitations
- Conclusion

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React, Vite |
| Visualization | Recharts |
| Backend | Python, FastAPI |
| Agent Orchestration | LangGraph |
| Data Processing | Pandas, NumPy |
| Data Validation | Pydantic |
| Large Language Model | Google Gemini |
| Market Data | Yahoo Finance |
| News Data | GDELT and RSS |
| Macroeconomic Data | World Bank |
| Live Progress | Server-Sent Events |
| Backend Server | Uvicorn |
| Testing | Pytest |
| Version Control | Git and GitHub |
| Planned Backend Hosting | Render |
| Planned Frontend Hosting | Vercel |

## System Workflow

1. The user enters a stock ticker, exchange, and historical analysis period.
2. The backend validates the stock instrument.
3. LangGraph initiates the three specialist agents.
4. Each specialist independently retrieves and analyzes relevant data.
5. Agent execution events are streamed to the frontend.
6. The Synthesis Agent combines the specialist findings.
7. The Reliability Engine evaluates the quality of the retrieved data.
8. The frontend displays the structured research memo, market charts, news sentiment, macroeconomic indicators, and reliability score.

## Data Reliability Score

The Reliability Engine calculates an independent score between 0 and 100 using five weighted parameters.

| Parameter | Weight |
|---|---:|
| Data Completeness | 30% |
| Data Freshness | 25% |
| Source Quality | 25% |
| Agent Execution | 10% |
| Data Consistency | 10% |

Formula:

R = 0.30C + 0.25F + 0.25S + 0.10A + 0.10V

The reliability score is a heuristic assessment of data quality. It does not represent stock prediction accuracy, investment confidence, or guaranteed financial returns.

In demo mode, the reliability score is displayed as N/A because synthetic data cannot establish real-world reliability.

## Project Structure

    the-research-desk/
        backend/
            app/
                agents/
                graph/
                providers/
                services/
                config.py
                main.py
                schemas.py
            tests/
            requirements.txt
            pyproject.toml
        frontend/
            src/
            package.json
            vite.config.js
        docs/
        .env.example
        .gitignore
        README.md
        ARCHITECTURE.md
        API_SETUP.md
        SETUP.md
        TESTING.md
        SECURITY.md
        DATA_DICTIONARY.md

## Local Installation

Create a root .env file using .env.example.

Configure DEMO_MODE=false to enable live data retrieval.

Set LLM_PROVIDER=gemini, provide a valid GEMINI_API_KEY, and configure an available Gemini model to enable LLM-powered analysis.

### Backend

Navigate to the backend directory, create a Python virtual environment, install the dependencies from requirements.txt, and start the FastAPI server.

    python -m uvicorn app.main:app --reload --port 8000

### Frontend

Navigate to the frontend directory and run:

    npm install
    npm run dev

Frontend URL: http://localhost:5173

Backend URL: http://127.0.0.1:8000

API Documentation: http://127.0.0.1:8000/docs

## Testing

The application includes automated backend tests covering instrument validation, data providers, agent execution, reliability calculation, synthesis, and workflow streaming.

Local automated tests and manual valid and invalid stock ticker checks were reported as successful.

## Limitations

- External data providers may experience outages or rate limits.
- Historical macroeconomic data may not reflect current economic conditions.
- News sentiment depends on available news coverage.
- Technical indicators do not guarantee future stock performance.
- LLM-generated research may contain inaccuracies.
- Reliability weights are heuristic and are not statistically calibrated probabilities.

## Future Scope

- Additional stock exchanges and financial data providers.
- Portfolio-level research.
- Improved source verification.
- Research report export.
- Historical research comparison.
- Caching and performance optimization.

## Disclaimer

The Research Desk is designed for educational research and decision-support purposes only. It is not an automated trading platform and does not provide personalized financial advice.