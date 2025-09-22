from fastapi.testclient import TestClient
from main import api

client = TestClient(api)

def test_index():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Message": "Welcome to the Ticket Booking System"}

def test_add_ticket():
    ticket_data = {
        "id": 1,
        "flight_name": "AirAsia",
        "flight_date": "2025-10-15",
        "flight_time": "14:30",
        "destination": "Singapore"
    }
    response = client.post("/ticket", json=ticket_data)
    assert response.status_code == 200
    assert response.json() == ticket_data

def test_get_tickets():
    response = client.get("/ticket")
    assert response.status_code == 200
    assert len(response.json()) >= 1  # At least one ticket exists

def test_update_ticket():
    updated_ticket = {
        "id": 1,
        "flight_name": "Emirates",
        "flight_date": "2025-11-20",
        "flight_time": "09:00",
        "destination": "Dubai"
    }
    response = client.put("/ticket/1", json=updated_ticket)
    assert response.status_code == 200
    assert response.json() == updated_ticket

def test_delete_ticket():
    response = client.delete("/ticket/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1

def test_delete_nonexistent_ticket():
    response = client.delete("/ticket/999")
    assert response.status_code == 200
    assert response.json() == {"error": "Ticket not found, deletion failed"}