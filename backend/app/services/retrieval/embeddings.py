from dataclasses import dataclass

from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models.document import Document, Embedding
from app.services.llm_client import LLMClientFactory


@dataclass
class EmbeddedChunk:
    vector_id: str
    embedding: list[float]
    metadata: dict


class EmbeddingService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.settings = get_settings()
        self.client = LLMClientFactory().create_client()

    def embed_chunks(self, document: Document, chunks: list[str]) -> list[EmbeddedChunk]:
        embeddings: list[EmbeddedChunk] = []
        for index, chunk in enumerate(chunks):
            vector = self._embed_text(chunk)
            vector_id = f"doc-{document.id}-chunk-{index}"
            db_embedding = Embedding(
                document_id=document.id,
                chunk_index=index,
                chunk_text=chunk,
                vector_id=vector_id,
                chunk_metadata={"document_id": document.id, "chunk_index": index},
            )
            self.db.add(db_embedding)
            embeddings.append(
                EmbeddedChunk(
                    vector_id=vector_id,
                    embedding=vector,
                    metadata={"document_id": document.id, "chunk_index": index, "chunk_text": chunk},
                )
            )
        self.db.commit()
        return embeddings

    def embed_query(self, text: str) -> list[float]:
        return self._embed_text(text)

    def _embed_text(self, text: str) -> list[float]:
        if self.client:
            response = self.client.embeddings.create(model=self.settings.openai_embedding_model, input=text)
            return response.data[0].embedding

        values = [0.0] * 64
        encoded = text.encode("utf-8", errors="ignore")
        for index, byte in enumerate(encoded):
            values[index % len(values)] += byte / 255.0
        norm = sum(value * value for value in values) ** 0.5 or 1.0
        return [value / norm for value in values]
