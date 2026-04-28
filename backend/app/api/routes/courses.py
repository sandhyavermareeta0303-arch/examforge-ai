from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import require_roles
from app.db.session import get_db
from app.models.user import ROLE_ADMIN, ROLE_STAFF, ROLE_TEACHER, User
from app.schemas.course import CourseCreate, CourseRead, SubjectCreate, SubjectRead
from app.services.catalog_service import CatalogService


router = APIRouter()


@router.get("/courses", response_model=list[CourseRead])
def list_courses(db: Session = Depends(get_db)) -> list[CourseRead]:
    """Public catalog listing (read-only)."""
    return CatalogService(db).list_courses()


@router.post("/courses", response_model=CourseRead, status_code=201)
def create_course(
    payload: CourseCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(ROLE_ADMIN, ROLE_TEACHER)),
) -> CourseRead:
    return CatalogService(db).create_course(payload)


@router.post("/subjects", response_model=SubjectRead, status_code=201)
def create_subject(
    payload: SubjectCreate,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(ROLE_ADMIN, ROLE_TEACHER, ROLE_STAFF)),
) -> SubjectRead:
    return CatalogService(db).create_subject(payload)
