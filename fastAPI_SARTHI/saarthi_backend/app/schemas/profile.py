from pydantic import BaseModel, Field

class ProfileRequest(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    location: str = Field(min_length=2, max_length=150)
    goal: str = Field(min_length=2, max_length=100)
    skills: list[str] = Field(min_length=1, max_length=20)
    budget: float = Field(ge=0)

class ProfileResponse(BaseModel):
    id: int
    name: str
    location: str
    goal: str
    skills: list[str]
    budget: float
    message: str
