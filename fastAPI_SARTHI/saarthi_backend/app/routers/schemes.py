import os
from dotenv import load_dotenv
from fastapi import APIRouter, Query
from app.schemas.scheme import SchemeRequest, SchemeResponse
from app.services.scheme_service import list_schemes, recommend_schemes
from app.services.orchestrator import get_schemes_by_role

load_dotenv()

try:
    from supabase import create_client
except ImportError:
    create_client = None

SUPABASE_URL = os.getenv("SUPABASE_URL", "").strip()
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "").strip()

supabase = (
    create_client(SUPABASE_URL, SUPABASE_KEY)
    if (create_client and SUPABASE_URL and SUPABASE_KEY)
    else None
)

router = APIRouter()


@router.get("")
def get_schemes(
    role: str | None = Query(
        default=None,
        description="User role: student, farmer, business, or senior",
    )
):
    if supabase:
        try:
            response = supabase.table("schemes").select("*").execute()
            if response.data:
                rows = response.data
                if role and "role" in rows[0]:
                    filtered = [
                        r
                        for r in rows
                        if str(r.get("role", "")).strip().lower() == role.strip().lower()
                    ]
                    if filtered:
                        rows = filtered
                return {
                    "source": "supabase_live",
                    "role": role.lower() if role else "all",
                    "schemes": rows,
                }
        except Exception as e:
            print(f"Supabase schemes fallback triggered: {e}")

    if role:
        return {
            "source": "verified_local_db",
            "role": role.lower(),
            "schemes": get_schemes_by_role(role),
        }
    return {
        "source": "verified_local_db",
        "schemes": list_schemes(),
    }


@router.post("/recommend", response_model=SchemeResponse)
def recommend(data: SchemeRequest):
    return recommend_schemes(data)