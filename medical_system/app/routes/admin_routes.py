from fastapi import APIRouter, Form
from app.config import supabase

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.post("/add_doctor")
def add_doctor(
    name: str = Form(...),
    specialization: str = Form(...),
    contact_number: str = Form(...),
    email: str = Form(...),
):
    """
    Admin adds a new doctor (authentication disabled).
    """
    doctor = {
        "name": name,
        "specialization": specialization,
        "contact_number": contact_number,
        "email": email,
    }
    res = supabase.table("doctors").insert(doctor).execute()
    return {"message": "Doctor added successfully", "doctor": res.data}
