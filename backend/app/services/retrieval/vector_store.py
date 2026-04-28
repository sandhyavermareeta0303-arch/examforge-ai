import json

import faiss
import numpy as np

from app.core.config import get_settings
from app.services.retrieval.embeddings import EmbeddedChunk


class VectorStoreService:
    def __init__(self) -> None:
        self.settings = get_settings()

    def upsert(self, chunks: list[EmbeddedChunk]) -> None:
        if not chunks:
            return

        vectors = np.array([chunk.embedding for chunk in chunks], dtype="float32")
        dimension = vectors.shape[1]
        index = self._load_or_create_index(dimension)
        index.add(vectors)
        faiss.write_index(index, str(self.settings.vector_index_path))

        metadata = self._load_metadata()
        metadata.extend({"vector_id": chunk.vector_id, **chunk.metadata} for chunk in chunks)
        self.settings.vector_metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    def search(self, query_embedding: list[float], top_k: int) -> list[dict]:
        if not self.settings.vector_index_path.exists():
            return []

        index = faiss.read_index(str(self.settings.vector_index_path))
        query = np.array([query_embedding], dtype="float32")
        distances, indices = index.search(query, top_k)
        metadata = self._load_metadata()

        results: list[dict] = []
        for score, row_index in zip(distances[0].tolist(), indices[0].tolist(), strict=False):
            if row_index < 0 or row_index >= len(metadata):
                continue
            item = metadata[row_index].copy()
            item["score"] = float(score)
            results.append(item)
        return results

    def _load_or_create_index(self, dimension: int) -> faiss.IndexFlatL2:
        if self.settings.vector_index_path.exists():
            return faiss.read_index(str(self.settings.vector_index_path))
        return faiss.IndexFlatL2(dimension)

    def _load_metadata(self) -> list[dict]:
        if not self.settings.vector_metadata_path.exists():
            return []
        return json.loads(self.settings.vector_metadata_path.read_text(encoding="utf-8"))
