from pydantic import BaseModel
from typing import Optional

class PatientCreate(BaseModel):
    name: str
    age: int
    gender: str
    symptoms: Optional[str] = None
    disease: Optional[str] = None
    doctor_id: Optional[str] = None

class PatientResponse(BaseModel):
    id: str
    name: str
    age: int
    gender: str
    symptoms: Optional[str]
    disease: Optional[str]
    doctor_id: Optional[str]
