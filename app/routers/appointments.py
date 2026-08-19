from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.appointment import (
    AppointmentCreate,
    AppointmentResponse,
)
from app.services.appointment_service import (
    create_appointment,
    get_appointment,
    get_appointments,
)

router = APIRouter(
    prefix="/appointments",
    tags=["Appointments"],
)


@router.get(
    "",
    response_model=list[AppointmentResponse],
)
def read_appointments(db: Session = Depends(get_db)):
    return get_appointments(db)


@router.post(
    "",
    response_model=AppointmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_appointment(
    appointment: AppointmentCreate,
    db: Session = Depends(get_db),
):
    result, error = create_appointment(db, appointment)

    if error == "patient":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found",
        )

    if error == "doctor":
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor not found",
        )

    if error == "overlap":
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Doctor already has an appointment during this time",
        )

    return result


@router.get(
    "/{appointment_id}",
    response_model=AppointmentResponse,
)
def read_appointment(
    appointment_id: int,
    db: Session = Depends(get_db),
):
    appointment = get_appointment(db, appointment_id)

    if not appointment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Appointment not found",
        )

    return appointment
