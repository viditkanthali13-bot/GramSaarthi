from pydantic import BaseModel

class MarketResponse(BaseModel):
    location: str
    stats: list[dict]
    opportunities: list[dict]
