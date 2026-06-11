from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional, List
from models import GenderEnum

class DoctorCreate(BaseModel):
    name: str
    specialty: str
    phone: str
    email: EmailStr

class DoctorResponse(BaseModel):
    id: int
    name: str
    specialty: str
    phone: str
    email: str

    class Config:
        from_attributes = True

class PatientCreate(BaseModel):
    name: str
    age: int
    gender: GenderEnum
    phone: str
    address: Optional[str] = None

class PatientResponse(BaseModel):
    id: int
    name: str
    age: int
    gender: GenderEnum
    phone: str
    address: Optional[str]

    class Config:
        from_attribute = True

class AppointmentCreate(BaseModel):
    doctor_id: int
    patient_id: int
    date: date
    reason: Optional[str] = None

class AppointmentResponse(BaseModel):
    id: int
    date: date
    reason: Optional[str]
    status: str
    doctor: DoctorResponse
    patient: PatientResponse

    class Config:
        from_attribute = True

