import os
from fastapi import APIRouter, Request
from app.services.rbac_service import require_role
from app.services.storage_service import storage

router = APIRouter(prefix="/api/v1/dashboard", tags=["dashboard"])


@router.get("/stats")
def stats(request: Request):
    require_role(request, "dashboard")
    return {
        "documents": len(storage.documents),
        "chunks": len(storage.chunks),
        "questions": len(storage.questions),
        "answers": len(storage.answers),
        "analyses": len(storage.analyses),
        "feedbackCount": len(storage.feedback),
        "mockLlm": os.getenv("MOCK_LLM", "true").lower() == "true",
    }
