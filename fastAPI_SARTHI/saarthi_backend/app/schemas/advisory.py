from pydantic import BaseModel, Field

class AdvisoryRequest(BaseModel):
    name: str = Field(min_length=2)
    business_type: str = Field(min_length=2)
    location: str = Field(min_length=2)
    total_business_cost: float = Field(gt=0)
    own_money: float = Field(ge=0)
    expected_monthly_income: float = Field(gt=0)
    monthly_expense: float = Field(ge=0)
    loan_period_years: int = Field(gt=0, le=30)
    interest_rate: float = Field(ge=0, le=50)
    moratorium_months: int = Field(default=0, ge=0, le=24)

class FinancialSummary(BaseModel):
    business_cost: float
    own_money: float
    required_loan: float
    monthly_emi: float
    monthly_profit: float
    remaining_cash_after_emi: float
    moratorium_months: int = 0

class RiskSummary(BaseModel):
    level: str
    reason: str

class AdvisoryResponse(BaseModel):
    business_type: str
    location: str
    financial_summary: FinancialSummary
    risk: RiskSummary
    recommended_schemes: list[dict]
    ai_recommendation: str

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)

class ChatResponse(BaseModel):
    reply: str
