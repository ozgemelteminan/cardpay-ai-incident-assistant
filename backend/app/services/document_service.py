
from .chunking_service import chunk_text


def ingest_document(storage, title: str, document_type: str, service: str, flow: str, content: str) -> dict:
    document_id = storage.next_id("doc")
    chunks = chunk_text(content)

    document = {
        "documentId": document_id,
        "title": title,
        "documentType": document_type,
        "service": service,
        "flow": flow,
        "content": content,
        "chunkCount": len(chunks),
        "ingestionStatus": "completed",
    }
    storage.documents[document_id] = document

    chunk_records = []
    for chunk in chunks:
        chunk_id = storage.next_id("chunk")
        metadata = {
            "documentType": document_type,
            "service": service,
            "flow": flow,
        }
        record = {
            "chunkId": chunk_id,
            "documentId": document_id,
            "title": title,
            "content": chunk,
            "metadata": metadata,
        }
        storage.chunks[chunk_id] = record
        storage.vector_store.add(chunk_id, document_id, title, chunk, metadata)
        chunk_records.append(record)

    storage.persist_document_and_chunks(document, chunk_records)

    return document
