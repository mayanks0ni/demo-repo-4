from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the vulnerable TaskVault API"}

def test_read_tasks():
    response = client.get("/api/tasks/")
    assert response.status_code == 200
    assert len(response.json()) > 0
