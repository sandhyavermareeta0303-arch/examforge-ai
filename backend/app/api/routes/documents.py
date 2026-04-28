from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, require_roles
from app.db.session import get_db
from app.models.user import ROLE_ADMIN, ROLE_STAFF, ROLE_TEACHER, User
from app.schemas.document import DocumentFetchRequest, DocumentFetchResponse, DocumentRead
from app.schemas.scan import DocumentScanRequest, DocumentScanResponse
from app.services.agent.web_fetcher import DocumentFetchService
from app.services.document_service import DocumentService
from app.services.scan_service import ScanService


router = APIRouter()


@router.get("/documents", response_model=list[DocumentRead])
def list_documents(
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
) -> list[DocumentRead]:
    return DocumentService(db).list_documents()


@router.post("/documents/upload", response_model=DocumentRead, status_code=201)
async def upload_document(
    course_id: int = Form(...),
    subject_id: int = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(ROLE_ADMIN, ROLE_TEACHER, ROLE_STAFF)),
) -> DocumentRead:
    if not file.filename:
        raise HTTPException(status_code=400, detail="Uploaded file must include a filename.")
    return await DocumentService(db).ingest_upload(course_id=course_id, subject_id=subject_id, upload=file)


@router.post("/fetch-documents", response_model=DocumentFetchResponse)
async def fetch_documents(
    payload: DocumentFetchRequest,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(ROLE_ADMIN, ROLE_TEACHER, ROLE_STAFF)),
) -> DocumentFetchResponse:
    return await DocumentFetchService(db).fetch(payload)


@router.post("/documents/scan", response_model=DocumentScanResponse)
def scan_documents(
    payload: DocumentScanRequest,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(ROLE_ADMIN, ROLE_TEACHER, ROLE_STAFF)),
) -> DocumentScanResponse:
    return ScanService(db).scan(payload)
