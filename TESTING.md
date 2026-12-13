# Testing and Validation

## Testing Strategy

The Research Desk uses automated backend testing and manual functional testing to validate the research workflow.

## Automated Tests

| Test File | Purpose |
|---|---|
| test_health.py | Backend health verification |
| test_instrument_validation.py | Stock instrument validation |
| test_market_provider.py | Market data provider testing |
| test_providers_2b_2e.py | Data provider validation |
| test_milestone3_agents.py | Specialist agent functionality |
| test_reliability_synthesis.py | Reliability and synthesis testing |
| test_stream.py | Workflow event streaming |

## Running Tests

Activate the backend virtual environment and execute:

    python -m pytest -v

## Manual Functional Testing

| Test Scenario | Reported Result |
|---|---|
| Indian stock research | Passed |
| US stock research | Passed |
| Valid ticker processing | Passed |
| Invalid ticker handling | Passed |
| Four-agent execution | Passed |
| Structured research memo | Passed |
| Numerical reliability score | Passed |
| Live data mode | Passed |
| Live workflow progress | Passed |
| Gemini configuration | Passed |

## Reliability Calculation Verification

A live RELIANCE.NS research run displayed the following values:

| Parameter | Score | Weight |
|---|---:|---:|
| Completeness | 100.0 | 0.30 |
| Freshness | 69.5 | 0.25 |
| Source Quality | 83.3 | 0.25 |
| Agent Execution | 100.0 | 0.10 |
| Data Consistency | 100.0 | 0.10 |

Calculated reliability:

30 + 17.375 + 20.825 + 10 + 10 = 88.2

Displayed reliability: 88.2/100.

The displayed score matches the weighted calculation.

## Frontend Production Build

Execute the following command inside the frontend directory:

    npm run build

A successful build generates the production dist directory.

## Test Status

All local backend automated tests and manual stock ticker checks were reported as successful by the developer.

Production deployment testing, hosted SSE verification, external provider failure simulation, and independent confirmation of actual Gemini synthesis remain final validation activities.

## Acceptance Criteria

- Valid stock tickers generate research reports.
- Invalid tickers do not generate misleading research reports.
- Specialist agents execute and report their status.
- The Synthesis Agent produces a structured research memo.
- Live research displays a numerical reliability score.
- Demo research does not claim real-world data reliability.
- The frontend receives workflow execution updates.