from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, require_roles
from app.db.session import get_db
from app.models.generated_paper import GeneratedPaper
from app.models.user import ROLE_ADMIN, ROLE_STUDENT, ROLE_TEACHER, User
from app.schemas.generation import (
    GeneratedPaperRead,
    PaperGenerationRequest,
    PaperGenerationResponse,
    QuestionGenerationRequest,
)
from app.services.generation.generator import GenerationService


router = APIRouter()


@router.get("/generated-papers", response_model=list[GeneratedPaperRead])
def list_generated_papers(
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
) -> list[GeneratedPaperRead]:
    papers = db.query(GeneratedPaper).order_by(GeneratedPaper.created_at.desc()).all()
    return [GeneratedPaperRead.model_validate(item) for item in papers]


@router.post("/generate-questions")
async def generate_questions(
    payload: QuestionGenerationRequest,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(ROLE_ADMIN, ROLE_TEACHER, ROLE_STUDENT)),
) -> dict:
    return await GenerationService(db).generate_questions(payload)


@router.post("/generate-paper", response_model=PaperGenerationResponse)
async def generate_paper(
    payload: PaperGenerationRequest,
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(ROLE_ADMIN, ROLE_TEACHER, ROLE_STUDENT)),
) -> PaperGenerationResponse:
    return await GenerationService(db).generate_paper(payload)


@router.get("/generated-papers/{paper_id}/download")
def download_paper(
    paper_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(get_current_user),
) -> FileResponse:
    paper = GenerationService(db).get_generated_paper(paper_id)
    return FileResponse(path=paper.output_path, filename=paper.slug + ".pdf", media_type="application/pdf")
