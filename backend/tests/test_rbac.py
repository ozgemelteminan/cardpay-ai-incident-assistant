from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_invalid_demo_role():
    response = client.get("/api/v1/dashboard/stats", headers={"X-Demo-Role": "SuperAdmin"})
    assert response.status_code == 400
    assert response.json()["errorCode"] == "INVALID_DEMO_ROLE"


def test_forbidden_role():
    response = client.post(
        "/api/v1/documents/ingest",
        json={
            "title": "x",
            "documentType": "error_code_documentation",
            "service": "issuer-gateway",
            "flow": "authorization",
            "content": "hello",
        },
        headers={"X-Demo-Role": "Intern"},
    )
    assert response.status_code == 403
    assert response.json()["errorCode"] == "ROLE_NOT_ALLOWED"
