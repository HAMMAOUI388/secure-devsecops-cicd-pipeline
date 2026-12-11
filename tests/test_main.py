from starlette.testclient import TestClient as TestClient  # noqa
from app.main import app

client = TestClient(app)
def test_root_endpoint():
    response= client.get("/")
    assert response.status_code == 200
    assert response.json()=={
        "message": "welcome to the secure devsecops plateform",
        "status":"running"
    }

def test_health_endpoint():
    response=client.get("/health")
    assert response.status_code ==200
    data= response.json()
    assert data["status"]=="healthy"
    assert "timestamp" in data