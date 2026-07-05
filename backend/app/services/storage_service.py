
from pathlib import Path
import json

from .vector_store import LocalVectorStore
from app.db.database import init_db, SessionLocal
from app.db import repositories as repo


class StorageService:
    def __init__(self):
        self.documents: dict[str, dict] = {}
        self.chunks: dict[str, dict] = {}
        self.questions: dict[str, dict] = {}
        self.answers: dict[str, dict] = {}
        self.analyses: dict[str, dict] = {}
        self.ticket_drafts: dict[str, dict] = {}
        self.feedback: dict[str, dict] = {}
        self.error_codes: dict[str, dict] = {}
        self.sample_incidents: list[dict] = []
        self.vector_store = LocalVectorStore()
        self.sample_loaded = False
        self.counters = {
            "doc": 0,
            "chunk": 0,
            "q": 0,
            "ans": 0,
            "analysis": 0,
            "ticket": 0,
            "fb": 0,
        }

        init_db()
        self.restore_from_db()

    def _sync_counter(self, prefix: str, item_id: str):
        try:
            number = int(item_id.split("_")[-1])
        except (ValueError, IndexError):
            return
        self.counters[prefix] = max(self.counters[prefix], number)

    def next_id(self, prefix: str) -> str:
        self.counters[prefix] += 1
        return f"{prefix}_{self.counters[prefix]:03d}"

    def restore_from_db(self):
        db = SessionLocal()
        try:
            for row in repo.list_documents(db):
                doc = {
                    "documentId": row.documentId,
                    "title": row.title,
                    "documentType": row.documentType,
                    "service": row.service,
                    "flow": row.flow,
                    "content": row.content,
                    "chunkCount": row.chunkCount,
                    "ingestionStatus": row.ingestionStatus,
                }
                self.documents[row.documentId] = doc
                self._sync_counter("doc", row.documentId)

            for row in repo.list_chunks(db):
                metadata = {
                    "documentType": row.documentType,
                    "service": row.service,
                    "flow": row.flow,
                }
                chunk = {
                    "chunkId": row.chunkId,
                    "documentId": row.documentId,
                    "title": row.title,
                    "content": row.content,
                    "metadata": metadata,
                }
                self.chunks[row.chunkId] = chunk
                self.vector_store.add(
                    row.chunkId,
                    row.documentId,
                    row.title,
                    row.content,
                    metadata,
                )
                self._sync_counter("chunk", row.chunkId)

            for row in repo.list_question_answers(db):
                self.questions[row.questionId] = {
                    "questionId": row.questionId,
                    "question": row.question,
                    "filters": {},
                }
                self.answers[row.answerId] = {
                    "answerId": row.answerId,
                    "answer": row.answer,
                    "confidence": row.confidence,
                    "sources": repo._loads(row.sourcesJson, []),
                }
                self._sync_counter("q", row.questionId)
                self._sync_counter("ans", row.answerId)

            for row in repo.list_incident_analyses(db):
                item = repo.analysis_row_to_dict(row)
                self.analyses[row.analysisId] = item
                self._sync_counter("analysis", row.analysisId)

            for row in repo.list_ticket_drafts(db):
                item = repo.ticket_row_to_dict(row)
                self.ticket_drafts[row.ticketDraftId] = item
                self._sync_counter("ticket", row.ticketDraftId)

            for row in repo.list_feedback(db):
                item = {
                    "feedbackId": row.feedbackId,
                    "targetType": row.targetType,
                    "targetId": row.targetId,
                    "rating": row.rating,
                    "isHelpful": row.isHelpful,
                    "comment": row.comment,
                    "status": "saved",
                    "createdAt": row.createdAt.isoformat() if row.createdAt else None,
                }
                self.feedback[row.feedbackId] = item
                self._sync_counter("fb", row.feedbackId)
        finally:
            db.close()

    def persist_document_and_chunks(self, document: dict, chunks: list[dict]):
        db = SessionLocal()
        try:
            repo.save_document(db, document)
            for chunk in chunks:
                repo.save_chunk(db, chunk)
        finally:
            db.close()

    def persist_question_answer(self, question_id: str, answer_id: str, question: str, answer: dict):
        db = SessionLocal()
        try:
            repo.save_question_answer(
                db,
                question_id=question_id,
                answer_id=answer_id,
                question=question,
                answer=answer["answer"],
                confidence=answer["confidence"],
                sources=answer["sources"],
            )
        finally:
            db.close()

    def persist_analysis(self, analysis_id: str, request_data: dict, analysis: dict):
        db = SessionLocal()
        try:
            repo.save_incident_analysis(
                db,
                analysis_id=analysis_id,
                request_data=request_data,
                analysis=analysis,
            )
        finally:
            db.close()

    def persist_ticket_draft(self, ticket_id: str, analysis_id: str, draft: dict):
        db = SessionLocal()
        try:
            repo.save_ticket_draft(
                db,
                ticket_draft_id=ticket_id,
                analysis_id=analysis_id,
                draft=draft,
            )
        finally:
            db.close()

    def persist_feedback(self, item: dict):
        db = SessionLocal()
        try:
            repo.save_feedback(
                db,
                feedback_id=item["feedbackId"],
                target_type=item["targetType"],
                target_id=item["targetId"],
                rating=item["rating"],
                is_helpful=item["isHelpful"],
                comment=item["comment"],
                created_at=item["createdAt"],
            )
        finally:
            db.close()

    def load_sample_data(self):
        if self.sample_loaded:
            return

        base = Path(__file__).resolve().parents[1] / "data"

        error_path = base / "sample_error_codes.json"
        if error_path.exists():
            for item in json.loads(error_path.read_text(encoding="utf-8")):
                self.error_codes[item["code"]] = item

        incident_path = base / "sample_incidents.json"
        if incident_path.exists():
            self.sample_incidents = json.loads(incident_path.read_text(encoding="utf-8"))

        doc_path = base / "sample_documents" / "error_codes.md"
        if doc_path.exists() and not self.documents:
            from .document_service import ingest_document

            ingest_document(
                self,
                title="Card Payment Error Codes",
                document_type="error_code_documentation",
                service="issuer-gateway",
                flow="authorization",
                content=doc_path.read_text(encoding="utf-8"),
            )

        self.sample_loaded = True


storage = StorageService()
