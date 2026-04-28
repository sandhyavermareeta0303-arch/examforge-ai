from fastapi import HTTPException, status
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.admin import AdminUser
from app.models.course import Course, Subject
from app.models.document import Document
from app.models.generated_paper import GeneratedPaper
from app.models.user import ROLE_ADMIN, User
from app.schemas.admin import AdminLoginRequest, AdminLoginResponse, AdminOverviewResponse, AdminUserRead
from app.services.llm_client import LLMClientFactory
from app.services.security import create_access_token, verify_password


class AdminService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def login(self, payload: AdminLoginRequest) -> AdminLoginResponse:
        identifier = payload.username.strip()
        user = (
            self.db.query(User)
            .filter(or_(User.username == identifier, User.email == identifier))
            .filter(User.role == ROLE_ADMIN)
            .first()
        )
        if user and user.is_active and verify_password(payload.password, user.password_hash):
            return AdminLoginResponse(
                access_token=create_access_token(user.username, role=user.role, user_id=user.id),
                username=user.username,
                full_name=user.full_name or user.username,
            )

        admin = self.db.query(AdminUser).filter(AdminUser.username == identifier).first()
        if not admin or not admin.is_active or not verify_password(payload.password, admin.password_hash):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid admin credentials.")
        return AdminLoginResponse(
            access_token=create_access_token(admin.username, role=ROLE_ADMIN, user_id=admin.id),
            username=admin.username,
            full_name=admin.full_name,
        )

    def overview(self, admin: AdminUser) -> AdminOverviewResponse:
        return AdminOverviewResponse(
            admin=AdminUserRead.model_validate(admin),
            totals={
                "courses": self.db.query(Course).count(),
                "subjects": self.db.query(Subject).count(),
                "documents": self.db.query(Document).count(),
                "generated_papers": self.db.query(GeneratedPaper).count(),
                "users": self.db.query(User).count(),
                "admins": self.db.query(User).filter(User.role == ROLE_ADMIN).count(),
                "teachers": self.db.query(User).filter(User.role == "teacher").count(),
                "students": self.db.query(User).filter(User.role == "student").count(),
                "staff": self.db.query(User).filter(User.role == "staff").count(),
            },
            llm={"provider": LLMClientFactory().provider_name()},
        )
