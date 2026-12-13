# System Architecture

## Architecture Overview

The Research Desk follows a modular client-server architecture with a multi-agent research backend.

The frontend handles user interaction and visualization. The backend manages instrument validation, data retrieval, agent orchestration, reliability calculation, and research synthesis.

## Architecture Layers

### Presentation Layer

React and Vite provide the user interface, research form, live workflow visualization, technical charts, reliability breakdown, and structured research memo.

### API Layer

FastAPI exposes backend functionality and manages request validation, research execution, response serialization, and event streaming.

### Orchestration Layer

LangGraph coordinates the execution of specialist agents and the Synthesis Agent.

The three specialist agents operate independently. The Synthesis Agent consumes their results after the specialist research stage.

### Agent Layer

The application contains four agents:

1. Market Intelligence Agent
2. News and Sentiment Agent
3. Macroeconomic Agent
4. Synthesis Agent

### Data Provider Layer

External data retrieval is separated from agent logic through dedicated provider modules.

The providers retrieve market data, financial news, instrument information, and macroeconomic indicators.

### Service Layer

The service layer contains LLM integration and deterministic reliability calculation.

The Reliability Engine is a separate service and is not considered a fifth agent.

## Workflow

    User Input
        |
    React Frontend
        |
    FastAPI Backend
        |
    Instrument Validation
        |
    LangGraph Orchestration
        |
        +-- Market Intelligence Agent
        +-- News and Sentiment Agent
        +-- Macroeconomic Agent
        |
    Specialist Results
        |
        +-- Synthesis Agent
        +-- Reliability Engine
        |
    Structured Research Response
        |
    Research Dashboard

## Live Workflow Progress

Server-Sent Events provide a unidirectional stream of execution updates from the backend to the frontend.

Agent statuses include pending, running, completed, failed, skipped, and unavailable.

The progress indicator is derived from actual execution events rather than artificial timers.

Finished agents contribute to workflow progress, while successful completion is tracked separately.

## LLM Integration

Google Gemini can be used for AI-assisted interpretation and research synthesis.

The application also supports deterministic mock processing and fallback behavior when an LLM request cannot be completed.

## Reliability Architecture

The Reliability Engine evaluates data completeness, freshness, source quality, agent execution, and consistency.

The calculation is independent of the LLM-generated research conclusion.

## Design Principles

- Separation of concerns.
- Modular agent implementation.
- Independent data retrieval.
- Evidence-oriented synthesis.
- Transparent data-quality assessment.
- Graceful failure handling.
- Secure environment-based configuration.