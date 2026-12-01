from pydantic import BaseModel, Field

class BusinessRequest(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    business_type: str = Field(min_length=2, max_length=100)
    location: str = Field(min_length=2, max_length=150)
    total_business_cost: float = Field(gt=0)
    own_money: float = Field(ge=0)
    expected_monthly_income: float = Field(gt=0)
    monthly_expense: float = Field(ge=0)
    loan_period_years: int = Field(gt=0, le=30)
    interest_rate: float = Field(ge=0, le=50)

class BusinessAnalysisResponse(BaseModel):
    business_type: str
    location: str
    financial_summary: dict
    risk: dict
    recommended_schemes: list[dict]
    ai_recommendation: str
