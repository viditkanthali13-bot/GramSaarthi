from fastapi import APIRouter
from app.schemas.profile import ProfileRequest, ProfileResponse
from app.services.profile_service import save_profile
router=APIRouter()
@router.post("", response_model=ProfileResponse)
def create_profile(data: ProfileRequest): return save_profile(data)
