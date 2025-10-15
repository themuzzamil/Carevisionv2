from app.config import supabase
from datetime import datetime

def add_patient(data):
    res = supabase.table("patient").insert(data).execute()
    return res.data

from app.config import supabase
from datetime import datetime


def upload_report(patient_id, uploaded_by, report_type, file):
    # Step 1: Build storage path
    file_path = f"reports/{patient_id}/{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.filename}"

    # Step 2: Read file bytes
    file_bytes = file.file.read()

    # Step 3: Upload to Supabase storage
    upload_response = supabase.storage.from_("patient-reports").upload(file_path, file_bytes)

    # ✅ Handle both dict & object return types safely
    error_msg = None
    if isinstance(upload_response, dict):
        error_msg = upload_response.get("error")
    elif hasattr(upload_response, "data") and hasattr(upload_response, "error"):
        error_msg = getattr(upload_response, "error", None)

    if error_msg:
        raise Exception(f"Upload failed: {error_msg}")

    # Step 4: Get public URL
    public_url = supabase.storage.from_("patient-reports").get_public_url(file_path)

    # Step 5: Insert record in patient_reports table
    record = {
        "patient_id": patient_id,
        "uploaded_by": uploaded_by,
        "report_type": report_type,
        "report_url": public_url,
    }
    res = supabase.table("patient_report").insert(record).execute()

    return {
        "message": "Report uploaded successfully",
        "url": public_url,
        "db_record": res.data
    }

# --------------------------------------------------------------------------
# 🧠 View AI Generated Reports
