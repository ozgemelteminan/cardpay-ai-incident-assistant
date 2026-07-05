from .error_code_service import get_payment_error_code
from .llm_service import incident_summary_from_evidence
from .log_parser_service import parse_log
from .retrieval_service import retrieve_chunks
from .similar_incident_service import find_similar_incidents


def analyze_incident(
    storage,
    payment_error_code: str,
    service: str,
    flow: str,
    log_message: str,
    additional_context: str | None = None,
) -> dict:
    parsed_log = parse_log(log_message)
    error_info = get_payment_error_code(storage, payment_error_code)

    chunks = retrieve_chunks(
        storage,
        f"{payment_error_code} {service} {flow} {log_message}",
        {"documentType": "error_code_documentation"},
    )
    similar = find_similar_incidents(storage, payment_error_code, service, flow, log_message)

    if payment_error_code == "91" or parsed_log.get("problemType") == "timeout":
        fallback_summary = "Issuer gateway tarafında timeout kaynaklı authorization failure olasılığı yüksek."
        root_causes = [
            {
                "cause": "Issuer response latency",
                "confidence": 0.82,
                "reason": "Payment error code 91 and AUTH_RESPONSE_TIMEOUT both point to issuer response delay.",
            }
        ]
        suggested_actions = [
            "issuer-gateway loglarını aynı timestamp için kontrol et",
            "aynı issuer için failure rate'e bak",
            "timeout configuration değişmiş mi kontrol et",
        ]
        confidence = 0.78
    else:
        fallback_summary = "Available evidence is not enough for a strong incident hypothesis."
        root_causes = [
            {
                "cause": "Insufficient evidence",
                "confidence": 0.2,
                "reason": "The provided evidence is limited.",
            }
        ]
        suggested_actions = ["Collect more logs and check related service metrics."]
        confidence = 0.2

    summary = incident_summary_from_evidence(
        payment_error_code=payment_error_code,
        service=service,
        flow=flow,
        log_message=log_message,
        additional_context=additional_context,
        parsed_log=parsed_log,
        error_info=error_info,
        chunks=chunks,
        similar_incidents=similar,
        fallback_summary=fallback_summary,
    )

    return {
        "summary": summary,
        "parsedLog": parsed_log,
        "paymentErrorCodeInfo": {
            "code": payment_error_code,
            "meaning": (error_info or {}).get("meaning"),
            "severity": (error_info or {}).get("severity"),
        },
        "likelyRootCauses": root_causes,
        "similarIncidents": similar,
        "suggestedActions": suggested_actions,
        "sources": [
            {
                "documentId": chunk["documentId"],
                "chunkId": chunk["chunkId"],
                "title": chunk["title"],
            }
            for chunk in chunks
        ],
        "confidence": confidence,
    }
