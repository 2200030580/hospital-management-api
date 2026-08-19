from fastapi import FastAPI

from app.routers import appointments, doctors, patients

app = FastAPI(
    title="Hospital Appointment Management API",
    version="1.0.0",
    description=("API for managing patients, doctors and appointments."),
)

app.include_router(patients.router)
app.include_router(doctors.router)
app.include_router(appointments.router)


@app.get("/")
def health_check():
    return {"message": "Hospital Appointment API is running"}
