
from .llm_service import ticket_draft_from_analysis_with_llm


def create_ticket_draft(storage, analysis_id: str) -> dict | None:
    analysis = storage.analyses.get(analysis_id)
    if analysis is None:
        return None

    ticket_id = storage.next_id("ticket")
    fallback_draft = {
        "ticketDraftId": ticket_id,
        "title": "Issuer Gateway Timeout on Authorization Flow",
        "description": "Transactions failed with payment error code 91 and AUTH_RESPONSE_TIMEOUT logs.",
        "impact": "Authorization flow may be affected for selected issuer transactions.",
        "suggestedInvestigation": [
            "Check issuer-gateway response time",
            "Review timeout configuration",
        ],
        "labels": [
            "card-payments",
            "issuer-gateway",
            "authorization",
            "timeout",
        ],
    }

    draft = ticket_draft_from_analysis_with_llm(analysis, fallback_draft)
    draft["ticketDraftId"] = ticket_id

    storage.ticket_drafts[ticket_id] = draft
    storage.persist_ticket_draft(ticket_id, analysis_id, draft)
    return draft
