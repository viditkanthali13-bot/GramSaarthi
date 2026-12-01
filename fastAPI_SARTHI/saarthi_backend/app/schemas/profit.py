from pydantic import BaseModel, Field

class ProfitRequest(BaseModel):
    monthly_income: float = Field(gt=0)
    monthly_expense: float = Field(ge=0)
    monthly_emi: float = Field(ge=0, default=0)

class ProfitResponse(BaseModel):
    monthly_income: float
    monthly_expense: float
    monthly_emi: float
    monthly_profit_before_emi: float
    remaining_cash_after_emi: float
