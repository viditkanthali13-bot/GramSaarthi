from fastapi import APIRouter

from app.schemas.loan import LoanRequest, LoanResponse
from app.schemas.emi import EMIRequest, EMIResponse
from app.schemas.profit import ProfitRequest, ProfitResponse
from app.schemas.risk import RiskRequest, RiskResponse

from app.services.loan_service import calculate_loan
from app.services.emi_service import calculate_emi
from app.services.profit_service import calculate_profit
from app.services.risk_service import calculate_risk

router = APIRouter()

@router.post("/loan", response_model=LoanResponse)
def loan(data: LoanRequest):
    return calculate_loan(data)

@router.post("/emi", response_model=EMIResponse)
def emi(data: EMIRequest):
    return calculate_emi(data)

@router.post("/profit", response_model=ProfitResponse)
def profit(data: ProfitRequest):
    return calculate_profit(data)

@router.post("/risk", response_model=RiskResponse)
def risk(data: RiskRequest):
    return calculate_risk(data)
