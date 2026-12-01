from pydantic import BaseModel, Field

class LoanRequest(BaseModel):
    total_business_cost: float = Field(gt=0)
    own_money: float = Field(ge=0)

class LoanResponse(BaseModel):
    total_business_cost: float
    own_money: float
    required_loan: float
