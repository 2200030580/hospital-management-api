from sqlalchemy.orm import Session

from app.models.appointment import Appointment
from app.models.doctor import Doctor
from app.models.patient import Patient
from app.schemas.appointment import AppointmentCreate


def get_appointments(db: Session):
    return db.query(Appointment).all()


def get_appointment(db: Session, appointment_id: int):
    return db.query(Appointment).filter(Appointment.id == appointment_id).first()


def create_appointment(
    db: Session,
    appointment: AppointmentCreate,
):
    patient = db.query(Patient).filter(Patient.id == appointment.patient_id).first()

    if not patient:
        return None, "patient"

    doctor = db.query(Doctor).filter(Doctor.id == appointment.doctor_id).first()

    if not doctor:
        return None, "doctor"

    overlapping = (
        db.query(Appointment)
        .filter(
            Appointment.doctor_id == appointment.doctor_id,
            Appointment.appointment_start < appointment.appointment_end,
            Appointment.appointment_end > appointment.appointment_start,
        )
        .first()
    )

    if overlapping:
        return None, "overlap"

    db_appointment = Appointment(
        patient_id=appointment.patient_id,
        doctor_id=appointment.doctor_id,
        appointment_start=appointment.appointment_start,
        appointment_end=appointment.appointment_end,
    )

    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)

    return db_appointment, None
