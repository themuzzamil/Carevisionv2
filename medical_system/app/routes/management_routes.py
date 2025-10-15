from fastapi import APIRouter, Form, UploadFile, File, HTTPException
from typing import List
from app.services.management_services import add_patient
from app.config import supabase
import uuid

router = APIRouter(prefix="/management", tags=["Management"])

# --------------------------------------------------------------------------
# 🧭 Management Dashboard
# --------------------------------------------------------------------------
@router.get("/dashboard")
def management_dashboard():
    return {"message": "Welcome Management! (Authentication disabled)"}


# --------------------------------------------------------------------------
# ➕ Add New Patient
# --------------------------------------------------------------------------
@router.post("/add_patient")
def create_patient(
    name: str = Form(...),
    age: int = Form(...),
    gender: str = Form(...),
    contact_number: str = Form(None),
    address: str = Form(None),
):
    """
    Management adds a new patient into the system.
    """
    patient_data = {
        "name": name,
        "age": age,
        "gender": gender,
        "contact_number": contact_number,
        "address": address,
        "created_by": "management@carevision.local",
    }

    try:
        result = add_patient(patient_data)
        return {"message": "Patient added successfully", "data": result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error adding patient: {e}")


# --------------------------------------------------------------------------
# 📤 Upload Multiple Reports (PDF, JPG, DOCX, etc.)
# --------------------------------------------------------------------------
@router.post("/upload_reports")
async def upload_patient_reports(
    patient_id: int = Form(...),
    report_type: str = Form(...),
    files: List[UploadFile] = File(...),
):
    """
    Upload multiple files (PDF, JPG, DOCX, etc.) for a patient.
    Each file is uploaded to Supabase Storage and logged in the DB.
    """
    uploaded_files = []

    for file in files:
        try:
            # ✅ Read file bytes from SpooledTemporaryFile
            file_bytes = await file.read()

            # ✅ Unique name for each upload
            file_id = str(uuid.uuid4())
            file_name = f"patient_{patient_id}/{file_id}_{file.filename}"

            # ✅ Upload the raw bytes to Supabase Storage
            supabase.storage.from_("patient-reports").upload(
                file_name,
                file_bytes,
                {"content-type": file.content_type}  # preserve MIME type
            )

            # ✅ Get public URL for the uploaded file
            public_url = supabase.storage.from_("patient-reports").get_public_url(file_name)

            # ✅ Log in database
            supabase.table("patient_report").insert({
                "patient_id": patient_id,
                "uploaded_by": "management@carevision.local",
                "report_type": report_type,
                "report_url": public_url,
                # "file_name": file.filename,
                # "mime_type": file.content_type,
            }).execute()

            uploaded_files.append({
                # "file_name": file.filename,
                "report_url": public_url,
                # "mime_type": file.content_type,
            })

        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"Upload failed for {file.filename}: {str(e)}"
            )

    return {
        "message": f"{len(uploaded_files)} file(s) uploaded successfully.",
        "uploaded_reports": uploaded_files,
    }

# --------------------------------------------------------------------------
@router.get("/view_ai_reports/{patient_id}")
def view_ai_reports(patient_id: int):
    """
    Management can view only successfully generated AI reports for a patient.
    (Excludes failed/error summaries.)
    """
    result = (
        supabase.table("ai_generated_reports")
        .select("id, patient_id, doctor_id, summary, created_at")
        .eq("patient_id", patient_id)
        .order("created_at", desc=True)
        .execute()
    )

    ai_reports = result.data or []

    # ✅ Filter out error summaries
    valid_reports = [
        r for r in ai_reports
        if r.get("summary") and not r["summary"].lower().startswith("ai summary generation error")
    ]

    if not valid_reports:
        raise HTTPException(status_code=404, detail="No valid AI-generated reports found for this patient.")

    # Optional: shorten overly long summaries for readability
    for r in valid_reports:
        if len(r["summary"]) > 2000:
            r["summary"] = r["summary"][:2000] + "..."

    return {
        "patient_id": patient_id,
        "total_reports": len(valid_reports),
        "ai_reports": valid_reports,
    }
