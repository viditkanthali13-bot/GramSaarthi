from pydantic import BaseModel, Field

class RiskRequest(BaseModel):
    monthly_income: float = Field(gt=0)
    monthly_expense: float = Field(ge=0)
    monthly_emi: float = Field(ge=0)

class RiskResponse(BaseModel):
    risk_level: str
    monthly_profit_before_emi: float
    monthly_emi: float
    remaining_cash_after_emi: float
    reason: str
