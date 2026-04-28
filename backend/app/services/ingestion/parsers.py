from pathlib import Path

from app.core.config import get_settings


class DocumentParser:
    def __init__(self) -> None:
        self.settings = get_settings()

    def parse(self, file_path: str) -> str:
        suffix = Path(file_path).suffix.lower()
        if suffix == ".pdf":
            return self._parse_pdf(file_path)
        if suffix == ".docx":
            return self._parse_docx(file_path)
        if suffix == ".txt":
            return Path(file_path).read_text(encoding="utf-8", errors="ignore")
        raise ValueError(f"Unsupported document format: {suffix}")

    def _parse_pdf(self, file_path: str) -> str:
        import pdfplumber

        text_parts: list[str] = []
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                extracted = page.extract_text() or ""
                if extracted.strip():
                    text_parts.append(extracted)

        if text_parts:
            return "\n".join(text_parts)
        return self._ocr_pdf(file_path)

    def _ocr_pdf(self, file_path: str) -> str:
        import fitz
        import pytesseract
        from PIL import Image

        if self.settings.tesseract_cmd:
            pytesseract.pytesseract.tesseract_cmd = self.settings.tesseract_cmd

        text_parts: list[str] = []
        with fitz.open(file_path) as pdf:
            for page in pdf:
                pix = page.get_pixmap(dpi=200)
                image = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
                text_parts.append(pytesseract.image_to_string(image))
        return "\n".join(text_parts)

    def _parse_docx(self, file_path: str) -> str:
        from docx import Document as DocxDocument

        document = DocxDocument(file_path)
        return "\n".join(paragraph.text for paragraph in document.paragraphs if paragraph.text.strip())
