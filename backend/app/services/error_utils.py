from datetime import datetime, timezone
from fastapi import HTTPException, Request


def trace_id(request: Request | None = None) -> str:
    if request is not None:
        incoming = request.headers.get("X-Trace-Id")
        if incoming:
            return incoming
    return "trc_demo"


def build_error(error_code: str, message: str, request: Request | None = None, details=None):
    return {
        "errorCode": error_code,
        "message": message,
        "traceId": trace_id(request),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "details": details or {},
    }


def raise_error(error_code: str, message: str, status_code: int, request: Request | None = None, details=None):
    raise HTTPException(
        status_code=status_code,
        detail=build_error(error_code, message, request, details),
    )
