from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routers import doctors, patients, appointments

Base.metadata.create_all(bind = engine)

app = FastAPI(
    title = "Hospital Management API",
    description = "Manage doctors, patients and appointments",
    version = "1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(doctors.router, prefix = "/doctors", tags = ["Doctors"])
app.include_router(patients.router, prefix = "/patients", tags = ["Patients"])
app.include_router(appointments.router, prefix = "/appointments", tags = ["Appointments"])

@app.get("/")
def root():
    return {"message": "Welcome to Hospital Management API"}