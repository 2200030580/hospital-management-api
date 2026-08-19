def create_patient(client):
    response = client.post(
        "/patients",
        json={
            "name": "Test Patient",
            "email": "test@example.com",
            "phone": "9876543210",
        },
    )

    assert response.status_code == 201

    return response.json()["id"]


def create_doctor(client):
    response = client.post(
        "/doctors",
        json={
            "name": "Dr. Test Doctor",
            "specialization": "Cardiology",
        },
    )

    assert response.status_code == 201

    return response.json()["id"]


def test_get_appointments_empty(client):
    response = client.get("/appointments")

    assert response.status_code == 200
    assert response.json() == []


def test_create_appointment(client):
    patient_id = create_patient(client)
    doctor_id = create_doctor(client)

    payload = {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "appointment_start": "2026-08-20T10:00:00",
        "appointment_end": "2026-08-20T11:00:00",
    }

    response = client.post("/appointments", json=payload)

    assert response.status_code == 201

    data = response.json()

    assert data["patient_id"] == patient_id
    assert data["doctor_id"] == doctor_id
    assert "id" in data


def test_get_appointment_by_id(client):
    patient_id = create_patient(client)
    doctor_id = create_doctor(client)

    payload = {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "appointment_start": "2026-08-21T10:00:00",
        "appointment_end": "2026-08-21T11:00:00",
    }

    create_response = client.post("/appointments", json=payload)

    assert create_response.status_code == 201

    appointment_id = create_response.json()["id"]

    response = client.get(f"/appointments/{appointment_id}")

    assert response.status_code == 200
    assert response.json()["id"] == appointment_id


def test_reject_overlapping_appointment(client):
    patient_id = create_patient(client)
    doctor_id = create_doctor(client)

    first_appointment = {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "appointment_start": "2026-08-22T10:00:00",
        "appointment_end": "2026-08-22T11:00:00",
    }

    first_response = client.post(
        "/appointments",
        json=first_appointment,
    )

    assert first_response.status_code == 201

    overlapping_appointment = {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "appointment_start": "2026-08-22T10:30:00",
        "appointment_end": "2026-08-22T11:30:00",
    }

    response = client.post(
        "/appointments",
        json=overlapping_appointment,
    )

    assert response.status_code == 409


def test_back_to_back_appointment_is_allowed(client):
    patient_id = create_patient(client)
    doctor_id = create_doctor(client)

    first_appointment = {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "appointment_start": "2026-08-23T10:00:00",
        "appointment_end": "2026-08-23T11:00:00",
    }

    first_response = client.post(
        "/appointments",
        json=first_appointment,
    )

    assert first_response.status_code == 201

    second_appointment = {
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "appointment_start": "2026-08-23T11:00:00",
        "appointment_end": "2026-08-23T12:00:00",
    }

    response = client.post(
        "/appointments",
        json=second_appointment,
    )

    assert response.status_code == 201


def test_get_missing_appointment(client):
    response = client.get("/appointments/9999")

    assert response.status_code == 404
