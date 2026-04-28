from urllib.parse import quote_plus

import httpx
from bs4 import BeautifulSoup
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models.course import Course, Subject
from app.models.document import Document
from app.schemas.document import DocumentFetchRequest, DocumentFetchResponse, DocumentRead
from app.services.ingestion.pipeline import IngestionPipeline
from app.services.storage.file_storage import FileStorageService


class DocumentFetchService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.settings = get_settings()
        self.storage = FileStorageService()
        self.pipeline = IngestionPipeline(db)

    async def fetch(self, payload: DocumentFetchRequest) -> DocumentFetchResponse:
        course = self.db.get(Course, payload.course_id)
        subject = self.db.get(Subject, payload.subject_id)
        if not course or not subject:
            raise HTTPException(status_code=404, detail="Course or subject not found.")

        queries = self._build_queries(payload)
        downloaded_documents: list[DocumentRead] = []

        async with httpx.AsyncClient(timeout=30.0, headers={"User-Agent": self.settings.fetch_user_agent}) as client:
            for query in queries:
                links = await self._search_links(client, query)
                for link in links[: payload.max_results]:
                    try:
                        path = await self.storage.download_to_documents(course.code, subject.code, link)
                    except Exception:
                        continue

                    document = Document(
                        course_id=course.id,
                        subject_id=subject.id,
                        title=path.stem,
                        source_type="web",
                        source_url=link,
                        file_path=str(path),
                        mime_type=self._guess_mime_type(str(path)),
                        status="stored",
                    )
                    self.db.add(document)
                    self.db.commit()
                    self.db.refresh(document)

                    processed = self.pipeline.process_document(document)
                    downloaded_documents.append(DocumentRead.model_validate(processed))
                    if len(downloaded_documents) >= payload.max_results:
                        return DocumentFetchResponse(
                            downloaded=len(downloaded_documents),
                            documents=downloaded_documents,
                            attempted_queries=queries,
                        )

        return DocumentFetchResponse(
            downloaded=len(downloaded_documents),
            documents=downloaded_documents,
            attempted_queries=queries,
        )

    def _build_queries(self, payload: DocumentFetchRequest) -> list[str]:
        base_terms = [
            f"{payload.course_name} {payload.subject_name} previous year question paper filetype:pdf",
            f"{payload.course_name} {payload.subject_name} syllabus pdf",
            f"{payload.course_name} {payload.subject_name} question bank pdf",
        ]
        for keyword in payload.topic_keywords:
            base_terms.append(f"{payload.course_name} {payload.subject_name} {keyword} study material pdf")
        return base_terms

    async def _search_links(self, client: httpx.AsyncClient, query: str) -> list[str]:
        url = f"https://duckduckgo.com/html/?q={quote_plus(query)}"
        response = await client.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        links: list[str] = []
        for anchor in soup.select("a.result__a"):
            href = anchor.get("href")
            if href and href.startswith("http"):
                links.append(href)
        return links

    def _guess_mime_type(self, path: str) -> str:
        if path.endswith(".pdf"):
            return "application/pdf"
        if path.endswith(".docx"):
            return "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        return "text/plain"
