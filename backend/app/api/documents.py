from fastapi import APIRouter, Request
from app.models.requests import DocumentIngestRequest
from app.services.document_service import ingest_document
from app.services.error_utils import raise_error
from app.services.rbac_service import require_role
from app.services.storage_service import storage
from app.services.validation_service import validate_document_metadata

router = APIRouter(prefix="/api/v1/documents", tags=["documents"])


@router.post("/ingest")
def ingest(req: DocumentIngestRequest, request: Request):
    require_role(request, "documents_ingest")
    validate_document_metadata(req.documentType, req.service, req.flow, request)
    doc = ingest_document(storage, req.title, req.documentType, req.service, req.flow, req.content)
    return {
        "documentId": doc["documentId"],
        "ingestionStatus": doc["ingestionStatus"],
        "chunkCount": doc["chunkCount"],
    }


@router.get("")
def list_documents(request: Request):
    require_role(request, "documents_read")
    return {
        "items": [
            {
                "documentId": doc["documentId"],
                "title": doc["title"],
                "documentType": doc["documentType"],
                "service": doc["service"],
                "flow": doc["flow"],
                "chunkCount": doc["chunkCount"],
                "ingestionStatus": doc["ingestionStatus"],
            }
            for doc in storage.documents.values()
        ]
    }


@router.get("/{document_id}")
def document_detail(document_id: str, request: Request):
    require_role(request, "documents_read")
    doc = storage.documents.get(document_id)
    if doc is None:
        raise_error("DOCUMENT_NOT_FOUND", "Document could not be found.", 404, request, {"documentId": document_id})
    return {
        "documentId": doc["documentId"],
        "title": doc["title"],
        "documentType": doc["documentType"],
        "service": doc["service"],
        "flow": doc["flow"],
        "contentPreview": doc["content"][:200],
        "chunkCount": doc["chunkCount"],
        "ingestionStatus": doc["ingestionStatus"],
    }


@router.get("/{document_id}/ingestion-status")
def ingestion_status(document_id: str, request: Request):
    require_role(request, "documents_read")
    doc = storage.documents.get(document_id)
    if doc is None:
        raise_error("DOCUMENT_NOT_FOUND", "Document could not be found.", 404, request, {"documentId": document_id})
    return {
        "documentId": doc["documentId"],
        "ingestionStatus": doc["ingestionStatus"],
        "progress": 100,
        "currentStep": "completed",
        "totalChunks": doc["chunkCount"],
        "processedChunks": doc["chunkCount"],
        "error": None,
    }
