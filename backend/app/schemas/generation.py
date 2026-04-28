from datetime import datetime

from pydantic import BaseModel, Field


class QuestionGenerationRequest(BaseModel):
    course_id: int
    subject_id: int
    topic: str
    difficulty: str = Field(pattern="^(easy|medium|hard)$")
    mcq_count: int = 5
    short_count: int = 3
    long_count: int = 2


class PaperGenerationRequest(BaseModel):
    course_id: int
    subject_id: int
    topic: str
    difficulty: str = Field(pattern="^(easy|medium|hard)$")
    title: str
    instructions: str | None = None
    mcq_count: int = 10
    short_count: int = 5
    long_count: int = 3


class GeneratedPaperRead(BaseModel):
    id: int
    course_id: int
    subject_id: int
    title: str
    slug: str
    output_path: str
    prompt_payload: dict
    output_payload: dict
    created_at: datetime

    model_config = {"from_attributes": True}


class PaperGenerationResponse(BaseModel):
    paper: GeneratedPaperRead
    download_url: str
