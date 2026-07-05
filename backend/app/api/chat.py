
from fastapi import APIRouter, Request
from app.models.requests import ChatAskRequest
from app.services.llm_service import answer_from_chunks
from app.services.masking_service import mask_text
from app.services.rbac_service import require_role
from app.services.retrieval_service import retrieve_chunks
from app.services.storage_service import storage

router = APIRouter(prefix="/api/v1/chat", tags=["chat"])


@router.post("/ask")
def ask(req: ChatAskRequest, request: Request):
    require_role(request, "chat")
    question = mask_text(req.question)
    question_id = storage.next_id("q")
    storage.questions[question_id] = {
        "questionId": question_id,
        "question": question,
        "filters": req.filters or {},
    }

    chunks = retrieve_chunks(storage, question, req.filters or {})
    result = answer_from_chunks(question, chunks)
    answer_id = storage.next_id("ans")
    answer = {
        "answerId": answer_id,
        "answer": result["answer"],
        "confidence": result["confidence"],
        "sources": result["sources"],
    }
    storage.answers[answer_id] = answer
    storage.persist_question_answer(question_id, answer_id, question, answer)
    return answer
