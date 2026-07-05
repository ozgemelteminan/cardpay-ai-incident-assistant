
from fastapi import APIRouter, Request
from app.models.requests import IncidentAnalyzeRequest
from app.services.error_utils import raise_error
from app.services.incident_analysis_service import analyze_incident
from app.services.masking_service import mask_text
from app.services.rbac_service import require_role
from app.services.storage_service import storage
from app.services.validation_service import validate_service_flow

router = APIRouter(prefix="/api/v1/incidents", tags=["incidents"])


@router.post("/analyze")
def analyze(req: IncidentAnalyzeRequest, request: Request):
    require_role(request, "incidents_analyze")
    validate_service_flow(req.service, req.flow, request)

    masked_log = mask_text(req.logMessage)
    masked_context = mask_text(req.additionalContext or "")

    result = analyze_incident(
        storage,
        payment_error_code=req.paymentErrorCode,
        service=req.service,
        flow=req.flow,
        log_message=masked_log,
        additional_context=masked_context,
    )
    analysis_id = storage.next_id("analysis")
    result = {"analysisId": analysis_id, **result}
    storage.analyses[analysis_id] = result

    storage.persist_analysis(
        analysis_id,
        {
            "paymentErrorCode": req.paymentErrorCode,
            "service": req.service,
            "flow": req.flow,
            "logMessage": masked_log,
            "additionalContext": masked_context,
        },
        result,
    )

    return result


@router.get("/{analysis_id}")
def get_analysis(analysis_id: str, request: Request):
    require_role(request, "incidents_read")
    analysis = storage.analyses.get(analysis_id)
    if analysis is None:
        raise_error(
            "ANALYSIS_NOT_FOUND",
            "Incident analysis could not be found.",
            404,
            request,
            {"analysisId": analysis_id},
        )
    return analysis
