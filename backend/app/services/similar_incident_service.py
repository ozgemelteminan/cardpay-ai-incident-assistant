def find_similar_incidents(storage, payment_error_code: str, service: str, flow: str, log_message: str) -> list[dict]:
    results = []
    log_upper = (log_message or "").upper()

    for incident in storage.sample_incidents:
        score = 0
        if incident.get("paymentErrorCode") == payment_error_code:
            score += 1
        if incident.get("affectedService") == service:
            score += 1
        if incident.get("flow") == flow:
            score += 1

        symptoms = incident.get("symptoms", "").upper()
        if any(token and token in symptoms for token in log_upper.split()):
            score += 1

        similarity = score / 4
        if similarity > 0:
            results.append(
                {
                    "incidentId": incident["incidentId"],
                    "similarity": round(similarity, 2),
                    "title": incident["title"],
                }
            )

    return sorted(results, key=lambda x: x["similarity"], reverse=True)
