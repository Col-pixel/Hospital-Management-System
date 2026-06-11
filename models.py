from sqlalchemy import Column, Integer, String, Date, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship
from database import Base
import enum

class GenderEnum(str, enum.Enum):
    male = "male"
    female = "female"
    other = "other"

class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key = True, index = True)
    name = Column(String(100), nullable = False)
    specialty = Column(String(100), nullable = False)
    phone = Column(String(100), unique = True, nullable = False)
    email = Column(String(100), unique = True, nullable = False)

    appointments = relationship("Appointment", back_populates = "doctor")

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key = True, index = True)
    name = Column(String(100), nullable = False)
    age = Column(Integer, nullable = False)
    gender = Column(Enum(GenderEnum), nullable = False)
    phone = Column(String(100), unique = True, nullable = False)
    address = Column(String(100), nullable = True)

    appointments = relationship("Appointment", back_populates = "patient")

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key = True, index = True)
    doctor_id = Column(Integer, ForeignKey("doctors.id"), nullable = False)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable = False)
    date = Column(Date, nullable = False)
    reason = Column(Text, nullable = True)
    status = Column(String(20), default = "scheduled")

    doctor = relationship("Doctor", back_populates = "appointments")
    patient = relationship("Patient", back_populates = "appointments")