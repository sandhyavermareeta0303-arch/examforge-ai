from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import urlparse

import httpx
from fastapi import UploadFile
from slugify import slugify

from app.core.config import get_settings


class FileStorageService:
    def __init__(self) -> None:
        self.settings = get_settings()

    async def save_upload(self, course_code: str, subject_code: str, upload: UploadFile) -> Path:
        extension = Path(upload.filename or "document.bin").suffix or ".bin"
        filename = f"{slugify(Path(upload.filename or 'document').stem)}-{int(datetime.now(UTC).timestamp())}{extension}"
        target_dir = self.settings.documents_root / course_code / subject_code
        target_dir.mkdir(parents=True, exist_ok=True)
        target_path = target_dir / filename

        with target_path.open("wb") as handle:
            while chunk := await upload.read(1024 * 1024):
                handle.write(chunk)
        await upload.close()
        return target_path

    async def download_to_documents(self, course_code: str, subject_code: str, url: str) -> Path:
        parsed = urlparse(url)
        extension = Path(parsed.path).suffix or ".pdf"
        filename = f"{slugify(Path(parsed.path).stem or 'fetched-document')}-{int(datetime.now(UTC).timestamp())}{extension}"
        target_dir = self.settings.documents_root / course_code / subject_code
        target_dir.mkdir(parents=True, exist_ok=True)
        target_path = target_dir / filename

        async with httpx.AsyncClient(timeout=60.0, follow_redirects=True) as client:
            response = await client.get(url)
            response.raise_for_status()
            target_path.write_bytes(response.content)
        return target_path

    def save_processed_text(self, course_code: str, subject_code: str, document_title: str, text: str) -> Path:
        filename = f"{slugify(document_title)}.txt"
        target_dir = self.settings.processed_root / course_code / subject_code
        target_dir.mkdir(parents=True, exist_ok=True)
        target_path = target_dir / filename
        target_path.write_text(text, encoding="utf-8")
        return target_path

    def build_generated_pdf_path(self, slug: str) -> Path:
        return self.settings.generated_root / f"{slug}.pdf"
