from fastapi import HTTPException, status
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.user import ALL_ROLES, User
from app.schemas.auth import (
    LoginRequest,
    LoginResponse,
    RegisterUserRequest,
    UpdateUserRequest,
    UserRead,
)
from app.services.security import create_access_token, hash_password, verify_password


class AuthService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def login(self, payload: LoginRequest) -> LoginResponse:
        identifier = payload.username.strip()
        user = (
            self.db.query(User)
            .filter(or_(User.username == identifier, User.email == identifier))
            .first()
        )
        if not user or not user.is_active or not verify_password(payload.password, user.password_hash):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials.")
        token = create_access_token(subject=user.username, role=user.role, user_id=user.id)
        return LoginResponse(access_token=token, user=UserRead.model_validate(user))

    def list_users(self) -> list[UserRead]:
        users = self.db.query(User).order_by(User.created_at.desc()).all()
        return [UserRead.model_validate(user) for user in users]

    def create_user(self, payload: RegisterUserRequest) -> UserRead:
        if payload.role not in ALL_ROLES:
            raise HTTPException(status_code=400, detail="Unknown role.")
        existing = (
            self.db.query(User)
            .filter(or_(User.username == payload.username, User.email == payload.email))
            .first()
        )
        if existing:
            raise HTTPException(status_code=409, detail="Username or email already exists.")
        user = User(
            username=payload.username.strip(),
            email=payload.email.strip().lower(),
            password_hash=hash_password(payload.password),
            full_name=payload.full_name or payload.username,
            role=payload.role,
            is_active=True,
        )
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return UserRead.model_validate(user)

    def update_user(self, user_id: int, payload: UpdateUserRequest) -> UserRead:
        user = self.db.get(User, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found.")
        if payload.full_name is not None:
            user.full_name = payload.full_name
        if payload.email is not None:
            user.email = payload.email.strip().lower()
        if payload.role is not None:
            if payload.role not in ALL_ROLES:
                raise HTTPException(status_code=400, detail="Unknown role.")
            user.role = payload.role
        if payload.is_active is not None:
            user.is_active = payload.is_active
        if payload.password:
            user.password_hash = hash_password(payload.password)
        self.db.commit()
        self.db.refresh(user)
        return UserRead.model_validate(user)

    def delete_user(self, user_id: int) -> None:
        user = self.db.get(User, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found.")
        self.db.delete(user)
        self.db.commit()
