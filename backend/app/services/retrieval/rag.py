from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models.document import Embedding
from app.services.retrieval.embeddings import EmbeddingService
from app.services.retrieval.vector_store import VectorStoreService


class RetrievalService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.settings = get_settings()
        self.embedding_service = EmbeddingService(db)
        self.vector_store = VectorStoreService()

    def retrieve_context(self, query: str, subject_id: int, top_k: int | None = None) -> list[dict]:
        embedding = self.embedding_service.embed_query(query)
        candidates = self.vector_store.search(embedding, top_k or self.settings.retrieval_top_k)
        filtered: list[dict] = []
        for candidate in candidates:
            row = self.db.execute(select(Embedding).where(Embedding.vector_id == candidate["vector_id"])).scalar_one_or_none()
            if row and row.document.subject_id == subject_id:
                filtered.append(
                    {
                        "vector_id": candidate["vector_id"],
                        "score": candidate["score"],
                        "chunk_text": row.chunk_text,
                        "document_id": row.document_id,
                        "chunk_index": row.chunk_index,
                    }
                )
        return filtered
