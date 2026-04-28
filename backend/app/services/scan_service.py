from pathlib import Path

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.course import Course, Subject
from app.models.document import Document
from app.schemas.document import DocumentRead
from app.schemas.scan import DocumentScanRequest, DocumentScanResponse
from app.services.ingestion.pipeline import IngestionPipeline


class ScanService:
    SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}

    def __init__(self, db: Session) -> None:
        self.db = db
        self.pipeline = IngestionPipeline(db)

    def scan(self, payload: DocumentScanRequest) -> DocumentScanResponse:
        course = self.db.get(Course, payload.course_id)
        subject = self.db.get(Subject, payload.subject_id)
        if not course or not subject:
            raise HTTPException(status_code=404, detail="Course or subject not found.")

        base_path = Path(payload.directory_path).expanduser().resolve()
        if not base_path.exists() or not base_path.is_dir():
            raise HTTPException(status_code=404, detail="Directory path not found.")

        pattern = "**/*" if payload.recursive else "*"
        indexed_documents: list[DocumentRead] = []
        for file_path in base_path.glob(pattern):
            if not file_path.is_file() or file_path.suffix.lower() not in self.SUPPORTED_EXTENSIONS:
                continue

            existing = self.db.query(Document).filter(Document.file_path == str(file_path)).first()
            if existing:
                continue

            document = Document(
                course_id=course.id,
                subject_id=subject.id,
                title=file_path.stem,
                source_type="local-scan",
                file_path=str(file_path),
                mime_type=self._guess_mime_type(file_path.suffix.lower()),
                status="stored",
            )
            self.db.add(document)
            self.db.commit()
            self.db.refresh(document)

            processed = self.pipeline.process_document(document)
            indexed_documents.append(DocumentRead.model_validate(processed))

        return DocumentScanResponse(indexed=len(indexed_documents), documents=indexed_documents)

    def _guess_mime_type(self, suffix: str) -> str:
        if suffix == ".pdf":
            return "application/pdf"
        if suffix == ".docx":
            return "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        return "text/plain"
