from fastapi import APIRouter, Request
from app.models.requests import TicketDraftRequest
from app.services.error_utils import raise_error
from app.services.rbac_service import require_role
from app.services.storage_service import storage
from app.services.ticket_draft_service import create_ticket_draft

router = APIRouter(prefix="/api/v1/tickets", tags=["tickets"])


@router.post("/draft")
def draft(req: TicketDraftRequest, request: Request):
    require_role(request, "tickets_draft")
    ticket = create_ticket_draft(storage, req.analysisId)
    if ticket is None:
        raise_error(
            "ANALYSIS_NOT_FOUND",
            "Incident analysis could not be found.",
            404,
            request,
            {"analysisId": req.analysisId},
        )
    return ticket
