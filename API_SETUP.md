# API and Data Provider Setup

## External Services

| Service | Purpose |
|---|---|
| Yahoo Finance | Historical stock market data |
| GDELT and RSS | Financial news retrieval |
| World Bank | Macroeconomic indicators |
| Google Gemini | AI-assisted analysis and synthesis |

## Gemini Configuration

1. Visit https://aistudio.google.com/apikey.
2. Sign in using a Google account.
3. Generate an API key.
4. Open the root .env file.
5. Set LLM_PROVIDER=gemini.
6. Assign the generated key to GEMINI_API_KEY.
7. Configure an available Gemini model using LLM_MODEL.
8. Restart the backend.

The locally tested model configuration is gemini-2.5-flash.

Model availability and usage quotas depend on the API provider.

## Environment Variables

| Variable | Purpose |
|---|---|
| APP_ENV | Application environment |
| DEMO_MODE | Enables or disables synthetic demo data |
| LOG_LEVEL | Backend logging level |
| LLM_PROVIDER | Selects the LLM provider |
| GEMINI_API_KEY | Gemini authentication |
| OPENROUTER_API_KEY | Optional OpenRouter authentication |
| LLM_MODEL | Selected model identifier |
| LLM_TIMEOUT_SECONDS | LLM request timeout |
| LLM_MAX_RETRIES | Maximum retry configuration |
| ENABLE_MACRO_AGENT | Enables macroeconomic analysis |
| VITE_API_BASE_URL | Frontend backend URL |

## Operating Modes

Demo mode uses synthetic sample data for demonstration.

Live mode retrieves external financial data.

The mock LLM provider can be used independently of demo mode.

## API Verification

The backend health endpoint is available at:

http://127.0.0.1:8000/health

Interactive API documentation is available at:

http://127.0.0.1:8000/docs

## Failure Handling

External services may return unavailable data, timeout errors, or rate-limit errors.

The application reports data limitations and supports deterministic LLM fallback.

## Security

Never expose real API keys in frontend source code, public repositories, screenshots, or documentation.

Store production API keys in the backend hosting platform's environment variables.