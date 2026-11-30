import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

@pytest.mark.parametrize("minutes, expected", [
    (10, 0), (15, 0), (16, 5), (30, 5), (60, 5), (61, 8), (130, 11), (1440, 40),
])
def test_fee(minutes, expected):
    response = client.post("/fee", json={"minutes": minutes})
    assert response.status_code == 200
    assert response.json()["fee"] == expected

@pytest.mark.parametrize("minutes", [-1, 1441])
def test_invalid_duration(minutes):
    response = client.post("/fee", json={"minutes": minutes})
    assert response.status_code == 422
