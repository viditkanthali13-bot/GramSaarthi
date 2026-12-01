from fastapi import APIRouter, HTTPException
from app.schemas.opportunity import Opportunity
from app.services.opportunity_service import list_opportunities, get_opportunity
router=APIRouter()
@router.get("", response_model=list[Opportunity])
def opportunities(category: str | None = None): return list_opportunities(category)
@router.get("/{opportunity_id}", response_model=Opportunity)
def opportunity(opportunity_id: str):
    item=get_opportunity(opportunity_id)
    if not item: raise HTTPException(status_code=404, detail="Opportunity not found")
    return item
