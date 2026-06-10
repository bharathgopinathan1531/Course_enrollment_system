from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_enrollments():
    response = client.get("/enrollments/")
    assert response.status_code == 200