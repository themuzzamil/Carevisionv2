# app/routes/auth_route.py
from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["Authentication (Disabled)"])

@router.get("/status")
def auth_status():
    """
    Placeholder route — authentication temporarily disabled.
    """
    return {"status": "Authentication disabled for now."}
