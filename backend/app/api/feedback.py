
from datetime import datetime, timezone
from fastapi import APIRouter, Request
from app.models.requests import FeedbackRequest
from app.services.error_utils import raise_error
from app.services.rbac_service import require_role
from app.services.storage_service import storage

router = APIRouter(prefix="/api/v1/feedback", tags=["feedback"])


def target_exists(target_type: str, target_id: str) -> bool:
    if target_type == "answer":
        return target_id in storage.answers
    if target_type == "analysis":
        return target_id in storage.analyses
    if target_type == "ticketDraft":
        return target_id in storage.ticket_drafts
    return False


@router.post("")
def save_feedback(req: FeedbackRequest, request: Request):
    require_role(request, "feedback")

    allowed = ["answer", "analysis", "ticketDraft"]
    if req.targetType not in allowed:
        raise_error(
            "INVALID_ENUM_VALUE",
            "targetType must be one of: answer, analysis, ticketDraft.",
            400,
            request,
            {"field": "targetType", "received": req.targetType, "allowedValues": allowed},
        )

    if not target_exists(req.targetType, req.targetId):
        raise_error(
            "FEEDBACK_TARGET_NOT_FOUND",
            "Feedback target could not be found.",
            404,
            request,
            {"targetType": req.targetType, "targetId": req.targetId},
        )

    feedback_id = storage.next_id("fb")
    created_at = datetime.now(timezone.utc).isoformat()
    item = {
        "feedbackId": feedback_id,
        "targetType": req.targetType,
        "targetId": req.targetId,
        "rating": req.rating,
        "isHelpful": req.isHelpful,
        "comment": req.comment,
        "status": "saved",
        "createdAt": created_at,
    }
    storage.feedback[feedback_id] = item
    storage.persist_feedback(item)

    return {
        "feedbackId": feedback_id,
        "targetType": req.targetType,
        "targetId": req.targetId,
        "status": "saved",
        "createdAt": created_at,
    }
