from app.config import supabase

def get_patient_reports(patient_id):
    res = supabase.table("patient_report").select("*").eq("patient_id", patient_id).execute()
    return res.data

def get_previous_followups(patient_id):
    res = supabase.table("doctor_followup").select("*").eq("patient_id", patient_id).order("created_at", desc=True).execute()
    return res.data

def add_followup(data):
    res = supabase.table("doctor_followup").insert(data).execute()
    return res.data
