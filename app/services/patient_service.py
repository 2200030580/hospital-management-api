from sqlalchemy.orm import Session

from app.models.patient import Patient
from app.schemas.patient import PatientCreate


def get_patients(db: Session):
    return db.query(Patient).all()


def get_patient(db: Session, patient_id: int):
    return db.query(Patient).filter(Patient.id == patient_id).first()


def create_patient(db: Session, patient: PatientCreate):
    existing = db.query(Patient).filter(Patient.email == patient.email).first()

    if existing:
        return None

    db_patient = Patient(
        name=patient.name,
        email=patient.email,
        phone=patient.phone,
    )

    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)

    return db_patient
