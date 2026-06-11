from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import Appointment, Doctor, Patient
from schemas import AppointmentCreate, AppointmentResponse
from typing import List

router = APIRouter()

@router.post("/", response_model = AppointmentResponse, status_code = 201)
def create_appointment(appt: AppointmentCreate, db: Session = Depends(get_db)):
    doctor = db.query(Doctor).filter(Doctor.id == appt.doctor_id).first()
    if not doctor:
        raise HTTPException(status_code = 404, detail = "Doctor not found")
    patient = db.query(Patient).filter(Patient.id == appt.patient_id).first()
    if not patient:
        raise HTTPException(status_code = 404, detail = "Patient not found")

    new_appt = Appointment(**appt.model_dump())
    db.add(new_appt)
    db.commit()
    db.refresh(new_appt)
    return new_appt

@router.get("/", response_model = List[AppointmentResponse])
def get_appointments(db: Session = Depends(get_db)):
    return db.query(Appointment).all()

@router.get("/{appt_id}", response_model = AppointmentResponse)
def get_appointment(appt_id: int, db: Session = Depends(get_db)):
    appt = db.query(Appointment).filter(Appointment.id == appt_id).first()
    if not appt:
        raise HTTPException(status_code = 404, detail = "Appointment not found")
    return appt

@router.delete("/{appt_id}", status_code = 204)
def delete_appointmment(appt_id: int, db: Session = Depends(get_db)):
    appt = db.query(Appointment).filter(Appointment.id == appt_id).first()

    if not appt:
        raise HTTPException(status_code = 404, detail = "Appointment not found")
    db.delete(appt)
    db.commit()