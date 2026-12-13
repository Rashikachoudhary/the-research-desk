# Security and Responsible Usage

## API Key Protection

API credentials must be stored in environment variables and must never be committed to GitHub.

The root .env file contains sensitive configuration. Only .env.example with placeholder values should be included in the public repository.

## Backend-Only Credentials

Gemini and other private service credentials must remain on the backend.

Frontend environment variables must not contain private API keys because frontend configuration may become visible in the browser.

## Input Validation

Stock ticker and exchange inputs are validated before research execution.

Invalid instruments should not produce misleading research reports.

## External API Safety

Timeouts, retries, unavailable data handling, and fallback behavior help manage external service failures.

## Cross-Origin Resource Sharing

Production CORS configuration should permit the intended frontend origin.

Production configuration must be reviewed before public deployment.

## GitHub Security

Before committing changes, verify that the following files and directories are excluded:

- .env
- Python virtual environments
- node_modules
- Python cache directories
- Local logs
- Generated build artifacts
- Private API credentials

If an API key is accidentally committed, revoke and regenerate it immediately.

## Data Reliability

The reliability score evaluates the quality of available research data.

It does not guarantee factual correctness, profitable investments, or future market performance.

## Responsible AI Usage

LLM-generated content should be treated as research assistance rather than independently verified financial advice.

Users should verify important financial information against authoritative sources.

## Disclaimer

The application is intended for educational and research purposes only.