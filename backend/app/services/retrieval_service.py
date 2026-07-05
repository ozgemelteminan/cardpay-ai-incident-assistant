def retrieve_chunks(storage, question: str, filters: dict | None = None, top_k: int = 5) -> list[dict]:
    return storage.vector_store.search(question, filters=filters, top_k=top_k)
