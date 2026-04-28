from pydantic import BaseModel

from app.schemas.document import DocumentRead


class DocumentScanRequest(BaseModel):
    course_id: int
    subject_id: int
    directory_path: str
    recursive: bool = True


class DocumentScanResponse(BaseModel):
    indexed: int
    documents: list[DocumentRead]
