from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_admin
from app.db.session import get_db
from app.models.admin import AdminUser
from app.models.generated_paper import GeneratedPaper
from app.schemas.admin import AdminLoginRequest, AdminLoginResponse, AdminOverviewResponse
from app.schemas.course import CourseRead
from app.schemas.document import DocumentRead
from app.schemas.generation import GeneratedPaperRead
from app.services.admin_service import AdminService
from app.services.catalog_service import CatalogService
from app.services.document_service import DocumentService


router = APIRouter(prefix="/admin")


@router.post("/login", response_model=AdminLoginResponse)
def admin_login(payload: AdminLoginRequest, db: Session = Depends(get_db)) -> AdminLoginResponse:
    return AdminService(db).login(payload)


@router.get("/overview", response_model=AdminOverviewResponse)
def admin_overview(
    db: Session = Depends(get_db),
    admin: AdminUser = Depends(get_current_admin),
) -> AdminOverviewResponse:
    return AdminService(db).overview(admin)


@router.get("/courses", response_model=list[CourseRead])
def admin_courses(
    db: Session = Depends(get_db),
    admin: AdminUser = Depends(get_current_admin),
) -> list[CourseRead]:
    return CatalogService(db).list_courses()


@router.get("/documents", response_model=list[DocumentRead])
def admin_documents(
    db: Session = Depends(get_db),
    admin: AdminUser = Depends(get_current_admin),
) -> list[DocumentRead]:
    return DocumentService(db).list_documents()


@router.get("/generated-papers", response_model=list[GeneratedPaperRead])
def admin_generated_papers(
    db: Session = Depends(get_db),
    admin: AdminUser = Depends(get_current_admin),
) -> list[GeneratedPaperRead]:
    papers = db.query(GeneratedPaper).order_by(GeneratedPaper.created_at.desc()).all()
    return [GeneratedPaperRead.model_validate(item) for item in papers]
