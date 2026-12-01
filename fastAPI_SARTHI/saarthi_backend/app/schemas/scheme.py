from pydantic import BaseModel, Field

class SchemeRequest(BaseModel):
    business_type: str = Field(min_length=2)
    location: str = Field(min_length=2)
    loan_amount: float = Field(gt=0)

class Scheme(BaseModel):
    name: str
    reason: str
    eligibility: str
    benefits: str
    source: str

class SchemeResponse(BaseModel):
    schemes: list[Scheme]
