from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_error_code_lookup():
    response = client.get("/api/v1/error-codes/91")
    assert response.status_code == 200
    assert response.json()["paymentErrorCode"] == "91"


def test_documents_loaded():
    response = client.get("/api/v1/documents")
    assert response.status_code == 200
    assert len(response.json()["items"]) >= 1


def test_chat_returns_sources():
    response = client.post(
        "/api/v1/chat/ask",
        json={"question": "91 hata kodu ne anlama geliyor?", "filters": {}},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["answerId"].startswith("ans_")
    assert body["sources"]


def test_chat_unsupported_question():
    response = client.post(
        "/api/v1/chat/ask",
        json={"question": "What is the capital of France?", "filters": {}},
    )
    assert response.status_code == 200
    assert response.json()["confidence"] == 0.0
    assert response.json()["sources"] == []


def test_incident_analysis_ticket_and_feedback():
    response = client.post(
        "/api/v1/incidents/analyze",
        json={
            "paymentErrorCode": "91",
            "service": "issuer-gateway",
            "logMessage": "AUTH_RESPONSE_TIMEOUT at issuer-gateway",
            "flow": "authorization",
        },
    )
    assert response.status_code == 200
    analysis = response.json()
    assert analysis["analysisId"].startswith("analysis_")
    assert analysis["parsedLog"]["event"] == "AUTH_RESPONSE_TIMEOUT"
    assert analysis["similarIncidents"][0]["incidentId"] == "INC-1042"

    get_response = client.get(f"/api/v1/incidents/{analysis['analysisId']}")
    assert get_response.status_code == 200

    ticket_response = client.post("/api/v1/tickets/draft", json={"analysisId": analysis["analysisId"]})
    assert ticket_response.status_code == 200
    ticket = ticket_response.json()
    assert ticket["ticketDraftId"].startswith("ticket_")

    feedback_response = client.post(
        "/api/v1/feedback",
        json={
            "targetType": "analysis",
            "targetId": analysis["analysisId"],
            "rating": 5,
            "isHelpful": True,
            "comment": "good",
        },
    )
    assert feedback_response.status_code == 200


def test_invalid_enum():
    response = client.post(
        "/api/v1/incidents/analyze",
        json={
            "paymentErrorCode": "91",
            "service": "issuerGateway",
            "logMessage": "AUTH_RESPONSE_TIMEOUT at issuer-gateway",
            "flow": "authorization",
        },
    )
    assert response.status_code == 400
    assert response.json()["errorCode"] == "INVALID_ENUM_VALUE"


def test_document_not_found():
    response = client.get("/api/v1/documents/doc_unknown")
    assert response.status_code == 404
    assert response.json()["errorCode"] == "DOCUMENT_NOT_FOUND"
