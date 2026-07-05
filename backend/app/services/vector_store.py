from .embedding_service import embed_text


class LocalVectorStore:
    def __init__(self):
        self.items: list[dict] = []

    def add(self, chunk_id: str, document_id: str, title: str, content: str, metadata: dict):
        self.items.append(
            {
                "chunkId": chunk_id,
                "documentId": document_id,
                "title": title,
                "content": content,
                "metadata": metadata,
                "embedding": embed_text(content),
            }
        )

    def search(self, query: str, filters: dict | None = None, top_k: int = 5) -> list[dict]:
        query_vec = embed_text(query)
        filters = filters or {}
        scored = []

        for item in self.items:
            metadata = item.get("metadata", {})
            if filters:
                is_match = True
                for key, value in filters.items():
                    if value and metadata.get(key) != value:
                        is_match = False
                        break
                if not is_match:
                    continue

            score = sum(a * b for a, b in zip(query_vec, item["embedding"]))
            scored.append((score, item))

        scored.sort(key=lambda x: x[0], reverse=True)
        return [{**item, "score": score} for score, item in scored[:top_k] if score > 0]
