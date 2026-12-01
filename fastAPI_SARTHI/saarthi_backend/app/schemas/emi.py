from pydantic import BaseModel, Field

class EMIRequest(BaseModel):
    loan_amount: float = Field(gt=0)
    interest_rate: float = Field(ge=0, le=50)
    loan_period_years: int = Field(gt=0, le=30)
    moratorium_months: int = Field(default=0, ge=0, le=24)

class EMIResponse(BaseModel):
    loan_amount: float
    interest_rate: float
    loan_period_years: int
    moratorium_months: int
    monthly_emi: float
    total_payment: float
    total_interest: float
