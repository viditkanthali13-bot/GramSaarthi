from fastapi import APIRouter
from app.services.opportunity_service import list_opportunities
router=APIRouter()
@router.get("")
def dashboard():
    return {"profile":{"name":"Ramesh Kumar","location":"Hazaribagh, Jharkhand","budget":100000,"goal":"Start a new business"},"next_step":"Compare 3 ideas","recommended_opportunities":list_opportunities(),"local_insight":{"title":"Local market opportunity","message":"Printing services are limited in demo data."},"government_support":{"count":3}}
