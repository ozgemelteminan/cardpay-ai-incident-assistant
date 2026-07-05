from fastapi import APIRouter, Request
from app.services.error_utils import raise_error
from app.services.rbac_service import require_role
from app.services.storage_service import storage

router = APIRouter(prefix="/api/v1/error-codes", tags=["error-codes"])


@router.get("/{payment_error_code}")
def get_error_code(payment_error_code: str, request: Request):
    require_role(request, "error_codes_read")
    item = storage.error_codes.get(payment_error_code)
    if item is None:
        raise_error(
            "PAYMENT_ERROR_CODE_NOT_FOUND",
            "Payment error code could not be found.",
            404,
            request,
            {"paymentErrorCode": payment_error_code},
        )
    return {
        "paymentErrorCode": item["code"],
        "meaning": item["meaning"],
        "category": item["category"],
        "possibleCauses": item["possibleCauses"],
        "relatedServices": item["relatedServices"],
        "severity": item["severity"],
        "suggestedActions": item["suggestedActions"],
    }
