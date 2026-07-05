def parse_log(log_message: str) -> dict:
    upper = (log_message or "").upper()
    lower = (log_message or "").lower()

    event = None
    service = None
    problem_type = None
    related_flow = None

    if "AUTH_RESPONSE_TIMEOUT" in upper:
        event = "AUTH_RESPONSE_TIMEOUT"
        problem_type = "timeout"
        related_flow = "authorization"
    elif "3DS_CALLBACK_FAILED" in upper:
        event = "3DS_CALLBACK_FAILED"
        problem_type = "connection_error"
        related_flow = "3d_secure"

    for candidate in ["issuer-gateway", "authorization-service", "switch-adapter", "acs-connector"]:
        if candidate in lower:
            service = candidate
            break

    return {
        "event": event,
        "service": service,
        "problemType": problem_type,
        "relatedFlow": related_flow,
    }
