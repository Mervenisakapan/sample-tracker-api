from  fastapi.testclient import TestClient 
from src.main import  app 

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_create_sample_requires_auth():
    response = client.post("/samples", json={"sample_code": "LAB-900", "sample_type": "serum", "measurement_value": 10.0})

    assert response.status_code in (401, 403) 

def test_get_missing_sample_returns_404():
    response = client.get("/samples/LAB-YOK-999")

    assert response.status_code == 404

def test_login_returns_token():
    response = client.post("/auth/login", json={"username": "merve", "password": "merve123"})

    assert response.status_code == 200

    assert "access_token" in response.json()




     
