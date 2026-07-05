import os
from fastapi import APIRouter

router = APIRouter(prefix="/api/v1", tags=["health"])


@router.get("/health")
def health():
    return {
        "status": "ok",
        "mockLlm": os.getenv("MOCK_LLM", "true").lower() == "true",
    }
