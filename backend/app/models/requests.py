from typing import Any, Dict, Optional
from pydantic import BaseModel, Field


class DocumentIngestRequest(BaseModel):
    title: str
    documentType: str
    service: str = "unknown"
    flow: str = "unknown"
    content: str


class ChatAskRequest(BaseModel):
    question: str
    filters: Optional[Dict[str, Any]] = None


class IncidentAnalyzeRequest(BaseModel):
    paymentErrorCode: str
    service: str
    logMessage: str
    flow: str
    timestamp: Optional[str] = None
    additionalContext: Optional[str] = None


class TicketDraftRequest(BaseModel):
    analysisId: str


class FeedbackRequest(BaseModel):
    targetType: str
    targetId: str
    rating: int = Field(ge=1, le=5)
    isHelpful: bool
    comment: Optional[str] = None
