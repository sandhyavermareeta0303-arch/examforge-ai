from datetime import datetime

from pydantic import BaseModel


class SubjectRead(BaseModel):
    id: int
    course_id: int
    name: str
    code: str
    description: str | None = None
    created_at: datetime

    model_config = {"from_attributes": True}


class CourseRead(BaseModel):
    id: int
    name: str
    code: str
    description: str | None = None
    created_at: datetime
    subjects: list[SubjectRead] = []

    model_config = {"from_attributes": True}


class CourseCreate(BaseModel):
    name: str
    code: str
    description: str | None = None


class SubjectCreate(BaseModel):
    course_id: int
    name: str
    code: str
    description: str | None = None
