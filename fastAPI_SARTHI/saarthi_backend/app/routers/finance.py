from fastapi import APIRouter
from app.schemas.finance import FinanceSummaryRequest, FinanceSummaryResponse
from app.services.finance_service import summary, cash_flow
router=APIRouter()
@router.post("/summary", response_model=FinanceSummaryResponse)
def finance_summary(data: FinanceSummaryRequest): return summary(data)
@router.get("/cash-flow")
def finance_cash_flow(): return cash_flow()
