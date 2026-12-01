from pydantic import BaseModel, Field

class FinanceSummaryRequest(BaseModel):
    starting_investment: float = Field(ge=0)
    monthly_income: float = Field(ge=0)
    monthly_expenses: float = Field(ge=0)
    monthly_emi: float = Field(ge=0)

class FinanceSummaryResponse(BaseModel):
    starting_investment: float
    monthly_income: float
    monthly_expenses: float
    monthly_emi: float
    surplus_before_emi: float
    remaining_cash_after_emi: float
