from fastapi import APIRouter
from app.schemas.market import MarketResponse
from app.services.market_service import get_market
router=APIRouter()
@router.get("", response_model=MarketResponse)
def market(location: str="Hazaribagh, Jharkhand"): return get_market(location)
