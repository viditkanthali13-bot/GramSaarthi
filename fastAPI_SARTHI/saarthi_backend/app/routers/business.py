from fastapi import APIRouter
from app.schemas.business import BusinessRequest, BusinessAnalysisResponse
from app.services.advisory_service import analyze_business

router = APIRouter()

@router.post("/analyze", response_model=BusinessAnalysisResponse)
def analyze_business_endpoint(data: BusinessRequest):
    return analyze_business(data)
