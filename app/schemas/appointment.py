from datetime import datetime

from pydantic import BaseModel, ConfigDict, model_validator


class AppointmentCreate(BaseModel):
    patient_id: int
    doctor_id: int
    appointment_start: datetime
    appointment_end: datetime

    @model_validator(mode="after")
    def validate_time_range(self):
        if self.appointment_end <= self.appointment_start:
            raise ValueError("appointment_end must be after appointment_start")

        return self


class AppointmentResponse(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    appointment_start: datetime
    appointment_end: datetime

    model_config = ConfigDict(from_attributes=True)
