from pydantic import BaseModel

class Opportunity(BaseModel):
    id: str
    name: str
    match: str
    investment: str
    demand: str
    risk: str
    description: str
    reasons: list[str]
    requirements: list[str]
    challenges: list[str]
