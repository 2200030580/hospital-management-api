def test_get_patients_empty(client):
    response = client.get("/patients")

    assert response.status_code == 200
    assert response.json() == []


def test_create_patient(client):
    payload = {
        "name": "Rahul Kumar",
        "email": "rahul@example.com",
        "phone": "9876543210",
    }

    response = client.post("/patients", json=payload)

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Rahul Kumar"
    assert data["email"] == "rahul@example.com"
    assert data["phone"] == "9876543210"
    assert "id" in data


def test_get_patient_by_id(client):
    payload = {
        "name": "Priya Kumar",
        "email": "priya@example.com",
        "phone": "9876543211",
    }

    create_response = client.post("/patients", json=payload)

    patient_id = create_response.json()["id"]

    response = client.get(f"/patients/{patient_id}")

    assert response.status_code == 200
    assert response.json()["id"] == patient_id
    assert response.json()["name"] == "Priya Kumar"


def test_get_missing_patient(client):
    response = client.get("/patients/9999")

    assert response.status_code == 404
