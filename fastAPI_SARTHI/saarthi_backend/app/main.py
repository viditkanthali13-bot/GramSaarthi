from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import (
    advisory,
    business,
    calculator,
    dashboard,
    finance,
    health,
    market,
    opportunities,
    profile,
    schemes,
    voice,
)

app = FastAPI(
    title="GramSaarthi — Multi-Agent Hyperlocal Advisory API",
    description="FastAPI backend for GramSaarthi: All-Age-Group Multi-Agent Career, Farm, Business & Financial Advisory System powered by local Ollama LLM.",
    version="1.0.0",
)

# Allow frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(business.router, prefix="/api/v1/business", tags=["Business"])
app.include_router(calculator.router, prefix="/api/v1/calculator", tags=["Calculators"])
app.include_router(schemes.router, prefix="/api/v1/schemes", tags=["Government Schemes"])
app.include_router(advisory.router, prefix="/api/v1/advisory", tags=["AI Advisory"])
app.include_router(voice.router, prefix="/api/v1/voice", tags=["Voice"])
app.include_router(opportunities.router, prefix="/api/v1/opportunities", tags=["Opportunities"])
app.include_router(market.router, prefix="/api/v1/market", tags=["Local Market"])
app.include_router(finance.router, prefix="/api/v1/finance", tags=["Finance"])
app.include_router(profile.router, prefix="/api/v1/profile", tags=["Profile / Onboarding"])
app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["Dashboard"])


@app.get("/")
def root():
    return {
        "project": "GramSaarthi",
        "message": "GramSaarthi Multi-Agent Advisory API is running",
        "docs": "/docs",
    }