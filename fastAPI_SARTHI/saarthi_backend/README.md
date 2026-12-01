# SIH 26091 FastAPI Backend

AI-Driven Hyper-Local Business Advisory and Financial Structuring Assistant for Rural Micro-Entrepreneurs.

## Current stage

This version is the independent FastAPI development stage.

It contains:
- Health endpoint
- Business analysis
- Loan calculation
- EMI calculation
- Profit calculation
- Rule-based risk calculation
- Temporary scheme recommendation
- Temporary AI advisory
- Temporary AI chat
- Voice endpoint placeholders

Database and real AI integration are intentionally left as the next phase.

## Run on Windows

Create a virtual environment:

    python -m venv .venv

Activate it in PowerShell:

    .\.venv\Scripts\Activate.ps1

Install dependencies:

    pip install -r requirements.txt

Run:

    uvicorn app.main:app --reload

Open:

    http://127.0.0.1:8000/docs

## Main API

GET  /health
POST /api/v1/business/analyze
POST /api/v1/calculator/loan
POST /api/v1/calculator/emi
POST /api/v1/calculator/profit
POST /api/v1/calculator/risk
GET  /api/v1/schemes
POST /api/v1/schemes/recommend
POST /api/v1/advisory/analyze
GET  /api/v1/advisory/{advisory_id}
POST /api/v1/advisory/chat
POST /api/v1/voice/transcribe
POST /api/v1/voice/respond


## Keyless AI setup

The supplied `ai_service.py` has been integrated into this FastAPI backend.
Because the Gemini `AQ...` API-key authentication was failing and Google Cloud
billing is not desired, this merged version uses **Ollama locally** instead.

No Gemini API key or Google Cloud account is required for the local AI path.

1. Install Ollama on Windows.
2. Start Ollama.
3. Pull the model used by the backend:
   `ollama pull llama3.2:3b`
4. Start FastAPI as usual:
   `python -m uvicorn app.main:app --reload`
5. Test `POST /api/v1/advisory/chat` in Swagger.

The existing FastAPI compatibility functions (`chat_response` and
`generate_ai_recommendation`) are preserved, so the existing advisory router
does not need to be rewritten.
