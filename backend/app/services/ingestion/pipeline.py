from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models.course import Course, Subject
from app.models.document import Document
from app.services.ingestion.chunking import chunk_text
from app.services.ingestion.parsers import DocumentParser
from app.services.retrieval.embeddings import EmbeddingService
from app.services.retrieval.vector_store import VectorStoreService
from app.services.storage.file_storage import FileStorageService


class IngestionPipeline:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.settings = get_settings()
        self.parser = DocumentParser()
        self.storage = FileStorageService()
        self.embedding_service = EmbeddingService(db)
        self.vector_store = VectorStoreService()

    def process_document(self, document: Document) -> Document:
        course = self.db.get(Course, document.course_id)
        subject = self.db.get(Subject, document.subject_id)
        if not course or not subject:
            raise HTTPException(status_code=404, detail="Course or subject not found for document processing.")

        text = self.parser.parse(document.file_path)
        if not text.strip():
            raise HTTPException(status_code=422, detail="No readable text could be extracted from the document.")

        processed_path = self.storage.save_processed_text(course.code, subject.code, document.title, text)
        chunks = chunk_text(text, self.settings.default_chunk_size, self.settings.default_chunk_overlap)
        embeddings = self.embedding_service.embed_chunks(document, chunks)
        self.vector_store.upsert(embeddings)

        document.processed_text_path = str(processed_path)
        document.doc_metadata = {"chunk_count": len(chunks), "char_count": len(text)}
        document.status = "indexed"
        self.db.add(document)
        self.db.commit()
        self.db.refresh(document)
        return document
