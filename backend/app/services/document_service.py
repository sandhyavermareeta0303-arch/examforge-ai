from pathlib import Path

from fastapi import HTTPException, UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.course import Course, Subject
from app.models.document import Document
from app.schemas.document import DocumentRead
from app.services.ingestion.pipeline import IngestionPipeline
from app.services.storage.file_storage import FileStorageService


class DocumentService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.storage = FileStorageService()
        self.pipeline = IngestionPipeline(db)

    def list_documents(self) -> list[DocumentRead]:
        documents = self.db.execute(select(Document).order_by(Document.created_at.desc())).scalars().all()
        return [DocumentRead.model_validate(document) for document in documents]

    async def ingest_upload(self, course_id: int, subject_id: int, upload: UploadFile) -> DocumentRead:
        course = self.db.get(Course, course_id)
        subject = self.db.get(Subject, subject_id)
        if not course or not subject:
            raise HTTPException(status_code=404, detail="Course or subject not found.")

        stored_path = await self.storage.save_upload(course.code, subject.code, upload)
        document = Document(
            course_id=course_id,
            subject_id=subject_id,
            title=Path(upload.filename).stem,
            file_path=str(stored_path),
            mime_type=upload.content_type,
            source_type="upload",
            status="stored",
        )
        self.db.add(document)
        self.db.commit()
        self.db.refresh(document)

        processed = self.pipeline.process_document(document)
        return DocumentRead.model_validate(processed)
