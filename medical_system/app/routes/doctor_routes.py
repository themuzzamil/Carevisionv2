# app/routes/doctor_routes.py
from fastapi import APIRouter, Form, HTTPException
from app.config import supabase
from app.services.ai_agent_services import generate_ai_summary_agent
from app.services.doctor_services import (
    get_patient_reports,
    get_previous_followups,
)

router = APIRouter(prefix="/doctor", tags=["Doctor"])

# --------------------------------------------------------------------------
# 🩺 Doctor Dashboard
# --------------------------------------------------------------------------
@router.get("/dashboard")
def doctor_dashboard():
    return {"message": "Welcome Doctor"}

# --------------------------------------------------------------------------
# 📄 View Patient Reports
# --------------------------------------------------------------------------
@router.get("/view_patient_reports/{patient_id}")
def view_reports(patient_id: int):
    reports = get_patient_reports(patient_id)
    if not reports:
        raise HTTPException(status_code=404, detail="No reports found for this patient.")
    return {"patient_id": patient_id, "reports": reports}

# --------------------------------------------------------------------------
# 📋 View Previous Followups + AI Reports
# --------------------------------------------------------------------------
@router.get("/view_followups/{patient_id}")
def view_followups(patient_id: int):
    """
    Doctor views all previous follow-ups and their associated AI summaries.
    """
    followups = (
        supabase.table("doctor_followup")
        .select("*")
        .eq("patient_id", patient_id)
        .order("created_at", desc=True)
        .execute()
        .data
    )

    ai_reports = (
        supabase.table("ai_generated_reports")
        .select("*")
        .eq("patient_id", patient_id)
        .order("id", desc=True)
        .execute()
        .data
    )

    if not followups and not ai_reports:
        raise HTTPException(status_code=404, detail="No previous follow-ups or AI reports found.")

    # Merge followups and their matching AI reports (if any)
    merged_data = []
    for f in followups:
        related_ai = next((a for a in ai_reports if a["followup_id"] == f["id"]), None)
        merged_data.append({
            "followup": f,
            "ai_summary": related_ai["summary"] if related_ai else "No AI summary available"
        })

    return {"patient_id": patient_id, "records": merged_data}

# --------------------------------------------------------------------------
# 🧠 Add Followup + Auto Generate AI Summary
# --------------------------------------------------------------------------
@router.post("/add_followup")
async def add_followup(
    patient_id: int = Form(...),
    doctor_id: int = Form(...),
    notes: str = Form(...),
    recommendations: str = Form(...),
    future_plan: str = Form(...)
):
    """
    Doctor adds a follow-up and an AI summary is automatically generated.
    """
    followup_record = {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "notes": notes,
        "recommendations": recommendations,
        "future_plan": future_plan,
    }

    inserted_followup = (
        supabase.table("doctor_followup")
        .insert(followup_record)
        .execute()
        .data[0]
    )

    patient = (
        supabase.table("patient")
        .select("*")
        .eq("id", patient_id)
        .execute()
        .data[0]
    )

    followups = (
        supabase.table("doctor_followup")
        .select("*")
        .eq("patient_id", patient_id)
        .execute()
        .data
    )

    reports = (
        supabase.table("patient_report")
        .select("report_url")
        .eq("patient_id", patient_id)
        .execute()
        .data
    )

    # AI Summary generation
    try:
        summary = await generate_ai_summary_agent(patient, followups, reports)
    except Exception as e:
        summary = f"AI summary generation error: {str(e)}"

    supabase.table("ai_generated_reports").insert({
        "patient_id": patient_id,
        "followup_id": inserted_followup["id"],
        "doctor_id": doctor_id,
        "summary": summary,
    }).execute()

    return {
        "message": "Follow-up added successfully and AI summary generated.",
        "data": {
            "followup": inserted_followup,
            "ai_summary": summary,
        },
    }
