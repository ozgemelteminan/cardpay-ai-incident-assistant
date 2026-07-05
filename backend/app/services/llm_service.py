from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

try:
    from dotenv import load_dotenv
except Exception:  # keeps MOCK_LLM=true tests safe even before installing python-dotenv
    load_dotenv = None


SUPPORTED_KEYWORDS = ["91", "05", "issuer", "switch", "timeout", "authorization", "hata", "error"]


def _load_env() -> None:
    if load_dotenv is None:
        return

    # app/services/llm_service.py -> services -> app -> backend -> project root
    backend_dir = Path(__file__).resolve().parents[2]
    project_root = Path(__file__).resolve().parents[3]

    load_dotenv(project_root / ".env")
    load_dotenv(backend_dir / ".env", override=True)


def is_mock_llm_enabled() -> bool:
    _load_env()
    return os.getenv("MOCK_LLM", "true").strip().lower() in {"1", "true", "yes", "on"}


def get_llm_provider() -> str:
    _load_env()
    return os.getenv("LLM_PROVIDER", "mock").strip().lower()


def _sources_from_chunks(chunks: list[dict]) -> list[dict]:
    return [
        {
            "documentId": chunk["documentId"],
            "chunkId": chunk["chunkId"],
            "title": chunk["title"],
        }
        for chunk in chunks
    ]


def _context_from_chunks(chunks: list[dict]) -> str:
    if not chunks:
        return ""

    parts = []
    for chunk in chunks:
        parts.append(
            "\\n".join(
                [
                    f"[Source: {chunk.get('title', 'Untitled')} / {chunk.get('chunkId', 'unknown')}]",
                    f"documentId: {chunk.get('documentId', 'unknown')}",
                    f"score: {chunk.get('score', 'n/a')}",
                    str(chunk.get("content", "")),
                ]
            )
        )
    return "\\n\\n---\\n\\n".join(parts)


def _safe_confidence_from_chunks(chunks: list[dict], default: float = 0.72) -> float:
    if not chunks:
        return 0.0

    raw_score = chunks[0].get("score")
    try:
        score = float(raw_score)
    except (TypeError, ValueError):
        return default

    # Local similarity scores are not guaranteed to be normalized.
    if score <= 0:
        return default
    return round(max(0.5, min(0.92, score)), 2)


def generate_with_groq(system_prompt: str, user_prompt: str, max_tokens: int = 700) -> str:
    _load_env()

    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is missing while MOCK_LLM=false and LLM_PROVIDER=groq."
        )

    try:
        from groq import Groq
    except ImportError as exc:
        raise RuntimeError(
            "Groq SDK is not installed. Run: pip install -r requirements.txt"
        ) from exc

    client = Groq(api_key=api_key)
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.1,
        max_tokens=max_tokens,
    )

    return response.choices[0].message.content


def _mock_answer_from_chunks(question: str, chunks: list[dict]) -> dict:
    question_lower = question.lower()

    if not chunks or not any(keyword in question_lower for keyword in SUPPORTED_KEYWORDS):
        return {
            "answer": "Available documents do not contain enough information to answer this question.",
            "confidence": 0.0,
            "sources": [],
        }

    if "91" in question_lower:
        answer = "91 hata kodu issuer veya switch sisteminin geçici olarak cevap veremediğini gösterebilir."
        confidence = 0.91
    elif "05" in question_lower:
        answer = "05 hata kodu Do Not Honor anlamına gelir; issuer transaction'ı reddetmiş olabilir."
        confidence = 0.85
    else:
        answer = "Retrieved documents contain related information. Please verify the cited sources for exact behavior."
        confidence = 0.55

    return {
        "answer": answer,
        "confidence": confidence,
        "sources": _sources_from_chunks(chunks),
    }


def answer_from_chunks(question: str, chunks: list[dict]) -> dict:
    if is_mock_llm_enabled() or get_llm_provider() != "groq":
        return _mock_answer_from_chunks(question, chunks)

    if not chunks:
        return {
            "answer": "Available documents do not contain enough information to answer this question.",
            "confidence": 0.0,
            "sources": [],
        }

    system_prompt = (
        "You are CardPay AI Incident Assistant, an internal fintech RAG assistant. "
        "Answer only using the provided retrieved context. "
        "If the context is not sufficient, say exactly: "
        "'Available documents do not contain enough information to answer this question.' "
        "Do not invent payment rules, incident causes, operational actions, systems, or policies. "
        "Keep the answer concise, technical, and useful for developers, QA engineers, and analysts."
    )

    user_prompt = (
        "Question:\\n"
        f"{question}\\n\\n"
        "Retrieved Context:\\n"
        f"{_context_from_chunks(chunks)}\\n\\n"
        "Write the answer in the same language as the question when possible.\\n"
        "Do not include uncited claims."
    )

    answer = generate_with_groq(system_prompt, user_prompt).strip()

    return {
        "answer": answer,
        "confidence": _safe_confidence_from_chunks(chunks),
        "sources": _sources_from_chunks(chunks),
    }


def incident_summary_from_evidence(
    payment_error_code: str,
    service: str,
    flow: str,
    log_message: str,
    additional_context: str | None,
    parsed_log: dict,
    error_info: dict | None,
    chunks: list[dict],
    similar_incidents: list[dict],
    fallback_summary: str,
) -> str:
    if is_mock_llm_enabled() or get_llm_provider() != "groq":
        return fallback_summary

    system_prompt = (
        "You are CardPay AI Incident Assistant. "
        "Generate a concise incident analysis summary only from the provided evidence. "
        "Do not invent root causes, systems, customer impact, or actions. "
        "If evidence is weak, clearly say that the hypothesis is weak."
    )

    user_prompt = (
        "Incident Evidence:\\n"
        f"paymentErrorCode: {payment_error_code}\\n"
        f"service: {service}\\n"
        f"flow: {flow}\\n"
        f"logMessage: {log_message}\\n"
        f"additionalContext: {additional_context or 'N/A'}\\n\\n"
        "Parsed Log:\\n"
        f"{json.dumps(parsed_log, ensure_ascii=False, indent=2)}\\n\\n"
        "Payment Error Code Info:\\n"
        f"{json.dumps(error_info or {}, ensure_ascii=False, indent=2)}\\n\\n"
        "Similar Incidents:\\n"
        f"{json.dumps(similar_incidents, ensure_ascii=False, indent=2)}\\n\\n"
        "Retrieved Context:\\n"
        f"{_context_from_chunks(chunks)}\\n\\n"
        "Return only a short technical summary paragraph."
    )

    return generate_with_groq(system_prompt, user_prompt, max_tokens=350).strip()


def _extract_json_object(text: str) -> dict[str, Any]:
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError("Groq response did not contain a JSON object.")

    return json.loads(text[start : end + 1])


def ticket_draft_from_analysis_with_llm(analysis: dict, fallback_draft: dict) -> dict:
    if is_mock_llm_enabled() or get_llm_provider() != "groq":
        return fallback_draft

    system_prompt = (
        "You are CardPay AI Incident Assistant. "
        "Create a concise Jira-style ticket draft only from the provided analysis. "
        "Do not invent systems, severity, or impact. "
        "Return only valid JSON, no markdown."
    )

    user_prompt = (
        "Analysis:\\n"
        f"{json.dumps(analysis, ensure_ascii=False, indent=2)}\\n\\n"
        "Return JSON with exactly these fields:\\n"
        "{\\n"
        '  "title": "string",\\n'
        '  "description": "string",\\n'
        '  "impact": "string",\\n'
        '  "suggestedInvestigation": ["string"],\\n'
        '  "labels": ["string"]\\n'
        "}"
    )

    text = generate_with_groq(system_prompt, user_prompt, max_tokens=600).strip()
    parsed = _extract_json_object(text)

    draft = fallback_draft.copy()
    for key in ["title", "description", "impact"]:
        if isinstance(parsed.get(key), str) and parsed[key].strip():
            draft[key] = parsed[key].strip()

    if isinstance(parsed.get("suggestedInvestigation"), list) and parsed["suggestedInvestigation"]:
        draft["suggestedInvestigation"] = [str(item) for item in parsed["suggestedInvestigation"]]

    if isinstance(parsed.get("labels"), list) and parsed["labels"]:
        draft["labels"] = [str(item) for item in parsed["labels"]]

    return draft
