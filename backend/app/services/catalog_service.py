from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload

from app.models.course import Course, Subject
from app.schemas.course import CourseCreate, CourseRead, SubjectCreate, SubjectRead


class CatalogService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_courses(self) -> list[CourseRead]:
        courses = (
            self.db.execute(select(Course).options(selectinload(Course.subjects)).order_by(Course.name.asc()))
            .scalars()
            .all()
        )
        return [CourseRead.model_validate(course) for course in courses]

    def create_course(self, payload: CourseCreate) -> CourseRead:
        existing = (
            self.db.query(Course)
            .filter((Course.name == payload.name) | (Course.code == payload.code))
            .first()
        )
        if existing:
            raise HTTPException(status_code=409, detail="A course with this name or code already exists.")
        course = Course(**payload.model_dump())
        self.db.add(course)
        try:
            self.db.commit()
        except IntegrityError as exc:
            self.db.rollback()
            raise HTTPException(status_code=409, detail="A course with this name or code already exists.") from exc
        self.db.refresh(course)
        return CourseRead.model_validate(course)

    def create_subject(self, payload: SubjectCreate) -> SubjectRead:
        course = self.db.get(Course, payload.course_id)
        if not course:
            raise HTTPException(status_code=404, detail="Course not found.")
        existing = (
            self.db.query(Subject)
            .filter(Subject.course_id == payload.course_id)
            .filter((Subject.name == payload.name) | (Subject.code == payload.code))
            .first()
        )
        if existing:
            raise HTTPException(
                status_code=409,
                detail="A subject with this name or code already exists in this course.",
            )
        subject = Subject(**payload.model_dump())
        self.db.add(subject)
        try:
            self.db.commit()
        except IntegrityError as exc:
            self.db.rollback()
            raise HTTPException(status_code=409, detail="Duplicate subject.") from exc
        self.db.refresh(subject)
        return SubjectRead.model_validate(subject)
