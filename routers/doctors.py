from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import Doctor
from schemas import DoctorCreate, DoctorResponse
from typing import List

router = APIRouter()

@router.post("/", response_model = DoctorResponse, status_code = status.HTTP_201_CREATED)
def create_doctor(doctor: DoctorCreate, db: Session = Depends(get_db)):
    """Register a new doctor"""
    existing = db.query(Doctor).filter(Doctor.email == doctor.email).first()
    if existing:
        raise HTTPException(status_code = 400, detail = "Email already registered")

    new_doctor = Doctor(**doctor.model_dump())

    db.add(new_doctor)
    db.commit()
    db.refresh(new_doctor)
    return new_doctor

@router.get("/", response_model = List[DoctorResponse])
def get_all_doctors(db: Session = Depends(get_db)):
    """Get all doctors"""
    return db.query(Doctor).all()

@router.get("/{doctor_id}", response_model = DoctorResponse)
def get_doctor(doctor_id: int, db: Session = Depends(get_db)):
    """Get a sing doctor id"""
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code = 404, detail = "Doctor not found")
    return doctor

@router.put("/{doctor_id}", response_model = DoctorResponse)
def update_doctor(doctor_id: int, updated: DoctorCreate, db: Session = Depends(get_db)):
    """Update doctor details"""
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code = 404, detail = "Doctor not found")

    for field, value in updated.model_dump().items():
        setattr(doctor, field, value)

    db.commit()
    db.refresh(doctor)
    return doctor

@router.delete("/{doctor_id}", status_code = status.HTTP_204_NO_CONTENT)
def delete_doctor(doctor_id: int, db: Session = Depends(get_db)):
    """Delete a doctor"""
    doctor = db.query(Doctor).filter(Doctor.id == doctor_id).first()
    if not doctor:
        raise HTTPException(status_code =  404, detail = "Doctor not found")

    db.delete(doctor)
    db.commit()