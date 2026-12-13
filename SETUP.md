# Local Development Setup

## Prerequisites

- Python 3.12 or 3.13
- Node.js and npm
- Git
- Visual Studio Code
- Internet connection for live data retrieval
- Google Gemini API key for LLM-powered analysis

## Environment Configuration

Open the project root directory and create a .env file using the provided template.

    Copy-Item .env.example .env

Configure the following environment variables:

    APP_ENV=development
    DEMO_MODE=false
    LOG_LEVEL=INFO

    LLM_PROVIDER=gemini
    GEMINI_API_KEY=your_api_key_here
    OPENROUTER_API_KEY=
    LLM_MODEL=gemini-2.5-flash
    LLM_TIMEOUT_SECONDS=30
    LLM_MAX_RETRIES=2

    ENABLE_MACRO_AGENT=true

    VITE_API_BASE_URL=http://127.0.0.1:8000

Replace the API key placeholder with a valid Gemini API key.

## Backend Setup

Open a terminal in the project root.

    cd backend
    py -3.13 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements.txt

Start the backend:

    python -m uvicorn app.main:app --reload --port 8000

Backend URL:

http://127.0.0.1:8000

Health endpoint:

http://127.0.0.1:8000/health

API documentation:

http://127.0.0.1:8000/docs

## Frontend Setup

Open a separate terminal in the project root.

    cd frontend
    npm install
    npm run dev

Frontend URL:

http://localhost:5173

## Running Research

1. Open the frontend.
2. Enter a valid stock ticker.
3. Select the stock exchange.
4. Select the historical analysis period.
5. Start the research workflow.
6. Observe live agent execution progress.
7. Review the research memo and reliability breakdown.

## Demo Mode

To run the application without real financial data, configure:

    DEMO_MODE=true
    LLM_PROVIDER=mock

Demo mode uses synthetic sample data and displays real-world data reliability as N/A.

## Running Tests

Inside the activated backend