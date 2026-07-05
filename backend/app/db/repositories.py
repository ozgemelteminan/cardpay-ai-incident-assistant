
import json

from sqlalchemy.orm import Session

from .models import (
    ChunkDB,
    DocumentDB,
    FeedbackDB,
    IncidentAnalysisDB,
    QuestionAnswerDB,
    TicketDraftDB,
)


def _json(value):
    return json.dumps(value, ensure_ascii=False)


def _loads(value, default):
    if value is None:
        return default
    try:
        return json.loads(value)
    except json.JSONDecodeError:
        return default


def save_document(db: Session, document: dict):
    row = DocumentDB(
        documentId=document["documentId"],
        title=document["title"],
        documentType=document["documentType"],
        service=document["service"],
        flow=document["flow"],
        content=document["content"],
        contentPreview=document["content"][:200],
        ingestionStatus=document["ingestionStatus"],
        chunkCount=document["chunkCount"],
    )
    db.merge(row)
    db.commit()
    return row


def save_chunk(db: Session, chunk: dict):
    metadata = chunk.get("metadata", {})
    row = ChunkDB(
        chunkId=chunk["chunkId"],
        documentId=chunk["documentId"],
        title=chunk["title"],
        content=chunk["content"],
        documentType=metadata.get("documentType", "unknown"),
        service=metadata.get("service", "unknown"),
        flow=metadata.get("flow", "unknown"),
    )
    db.merge(row)
    db.commit()
    return row


def list_documents(db: Session):
    return db.query(DocumentDB).order_by(DocumentDB.createdAt.desc()).all()


def list_chunks(db: Session):
    return db.query(ChunkDB).all()


def list_question_answers(db: Session):
    return db.query(QuestionAnswerDB).all()


def list_incident_analyses(db: Session):
    return db.query(IncidentAnalysisDB).all()


def list_ticket_drafts(db: Session):
    return db.query(TicketDraftDB).all()


def list_feedback(db: Session):
    return db.query(FeedbackDB).all()


def save_question_answer(
    db: Session,
    *,
    question_id: str,
    answer_id: str,
    question: str,
    answer: str,
    confidence: float,
    sources: list,
):
    row = QuestionAnswerDB(
        questionId=question_id,
        answerId=answer_id,
        question=question,
        answer=answer,
        confidence=confidence,
        sourcesJson=_json(sources),
    )
    db.merge(row)
    db.commit()
    return row


def save_incident_analysis(
    db: Session,
    *,
    analysis_id: str,
    request_data: dict,
    analysis: dict,
):
    row = IncidentAnalysisDB(
        analysisId=analysis_id,
        paymentErrorCode=request_data.get("paymentErrorCode", ""),
        service=request_data.get("service", ""),
        flow=request_data.get("flow", ""),
        logMessage=request_data.get("logMessage", ""),
        additionalContext=request_data.get("additionalContext"),
        summary=analysis.get("summary", ""),
        parsedLogJson=_json(analysis.get("parsedLog", {})),
        paymentErrorCodeInfoJson=_json(analysis.get("paymentErrorCodeInfo", {})),
        likelyRootCausesJson=_json(analysis.get("likelyRootCauses", [])),
        similarIncidentsJson=_json(analysis.get("similarIncidents", [])),
        suggestedActionsJson=_json(analysis.get("suggestedActions", [])),
        sourcesJson=_json(analysis.get("sources", [])),
        confidence=analysis.get("confidence", 0.0),
    )
    db.merge(row)
    db.commit()
    return row


def analysis_row_to_dict(row: IncidentAnalysisDB):
    return {
        "analysisId": row.analysisId,
        "summary": row.summary,
        "parsedLog": _loads(row.parsedLogJson, {}),
        "paymentErrorCodeInfo": _loads(row.paymentErrorCodeInfoJson, {}),
        "likelyRootCauses": _loads(row.likelyRootCausesJson, []),
        "similarIncidents": _loads(row.similarIncidentsJson, []),
        "suggestedActions": _loads(row.suggestedActionsJson, []),
        "sources": _loads(row.sourcesJson, []),
        "confidence": row.confidence,
    }


def save_ticket_draft(
    db: Session,
    *,
    ticket_draft_id: str,
    analysis_id: str,
    draft: dict,
):
    row = TicketDraftDB(
        ticketDraftId=ticket_draft_id,
        analysisId=analysis_id,
        title=draft.get("title", ""),
        description=draft.get("description", ""),
        impact=draft.get("impact", ""),
        suggestedInvestigationJson=_json(draft.get("suggestedInvestigation", [])),
        labelsJson=_json(draft.get("labels", [])),
    )
    db.merge(row)
    db.commit()
    return row


def ticket_row_to_dict(row: TicketDraftDB):
    return {
        "ticketDraftId": row.ticketDraftId,
        "title": row.title,
        "description": row.description,
        "impact": row.impact,
        "suggestedInvestigation": _loads(row.suggestedInvestigationJson, []),
        "labels": _loads(row.labelsJson, []),
    }


def save_feedback(
    db: Session,
    *,
    feedback_id: str,
    target_type: str,
    target_id: str,
    rating: int,
    is_helpful: bool,
    comment: str | None,
    created_at: str,
):
    row = FeedbackDB(
        feedbackId=feedback_id,
        targetType=target_type,
        targetId=target_id,
        rating=rating,
        isHelpful=is_helpful,
        comment=comment,
    )
    db.merge(row)
    db.commit()
    return row


def dashboard_counts(db: Session):
    return {
        "documents": db.query(DocumentDB).count(),
        "chunks": db.query(ChunkDB).count(),
        "questions": db.query(QuestionAnswerDB).count(),
        "answers": db.query(QuestionAnswerDB).count(),
        "analyses": db.query(IncidentAnalysisDB).count(),
        "feedbackCount": db.query(FeedbackDB).count(),
    }
