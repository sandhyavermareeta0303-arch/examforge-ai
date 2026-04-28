from datetime import datetime

from pydantic import BaseModel


class DocumentRead(BaseModel):
    id: int
    course_id: int
    subject_id: int
    title: str
    source_type: str
    source_url: str | None = None
    file_path: str
    processed_text_path: str | None = None
    mime_type: str | None = None
    doc_metadata: dict = {}
    status: str
    created_at: datetime

    model_config = {"from_attributes": True}


class DocumentFetchRequest(BaseModel):
    course_id: int
    subject_id: int
    course_name: str
    subject_name: str
    topic_keywords: list[str] = []
    max_results: int = 5


class DocumentFetchResponse(BaseModel):
    downloaded: int
    documents: list[DocumentRead]
    attempted_queries: list[str]
