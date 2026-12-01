from typing import Any
from fastapi import APIRouter
from pydantic import BaseModel, ConfigDict, Field

from app.schemas.advisory import AdvisoryRequest, AdvisoryResponse
from app.services.advisory_service import generate_advisory
from app.services.orchestrator import run_gramsaarthi_chat

router = APIRouter()


class MultiAgentChatRequest(BaseModel):
    model_config = ConfigDict(extra="allow")

    message: str = Field(..., min_length=1)
    role: str = "business"
    age_group: str = "All Ages"
    state: str = "Punjab"
    district: str = "Phagwara"
    budget: str = "₹50,000 – ₹1 lakh"
    business: str = "General"
    details: dict[str, Any] = Field(default_factory=dict)
    language: str = "Hindi"


@router.post("/analyze", response_model=AdvisoryResponse)
def analyze(data: AdvisoryRequest):
    return generate_advisory(data)


@router.post("/chat")
def chat(data: MultiAgentChatRequest):
    return run_gramsaarthi_chat(data.model_dump())


@router.get("/{advisory_id}")
def get_advisory(advisory_id: int):
    return {
        "id": advisory_id,
        "status": "ready",
        "message": "Advisory session endpoint active.",
    }