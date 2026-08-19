def test_get_doctors_empty(client):
    response = client.get("/doctors")

    assert response.status_code == 200
    assert response.json() == []


def test_create_doctor(client):
    payload = {
        "name": "Dr. Priya Sharma",
        "specialization": "Cardiology",
    }

    response = client.post("/doctors", json=payload)

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == "Dr. Priya Sharma"
    assert data["specialization"] == "Cardiology"
    assert "id" in data


def test_get_doctor_by_id(client):
    payload = {
        "name": "Dr. Arun Kumar",
        "specialization": "Neurology",
    }

    create_response = client.post("/doctors", json=payload)

    doctor_id = create_response.json()["id"]

    response = client.get(f"/doctors/{doctor_id}")

    assert response.status_code == 200
    assert response.json()["id"] == doctor_id
    assert response.json()["name"] == "Dr. Arun Kumar"


def test_get_missing_doctor(client):
    response = client.get("/doctors/9999")

    assert response.status_code == 404
