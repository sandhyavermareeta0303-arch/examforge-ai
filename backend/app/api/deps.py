from collections.abc import Callable, Iterable

from fastapi import Depends, Header, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.admin import AdminUser
from app.models.user import ROLE_ADMIN, User
from app.services.security import decode_access_token


def get_current_user(
    authorization: str | None = Header(default=None),
    db: Session = Depends(get_db),
) -> User:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing auth token.")
    payload = decode_access_token(authorization.split(" ", 1)[1])
    subject = payload.get("sub")
    if not subject:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token payload.")
    user = db.query(User).filter(User.username == subject).first()
    if not user or not user.is_active:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found or inactive.")
    return user


def require_roles(*roles: str) -> Callable[[User], User]:
    allowed: Iterable[str] = roles

    def _checker(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in allowed:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Role '{current_user.role}' is not permitted for this action.",
            )
        return current_user

    return _checker


def get_current_admin(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> AdminUser:
    if current_user.role != ROLE_ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin role required.")
    legacy = db.query(AdminUser).filter(AdminUser.username == current_user.username).first()
    if legacy:
        return legacy
    legacy = AdminUser(
        username=current_user.username,
        password_hash=current_user.password_hash,
        full_name=current_user.full_name or current_user.username,
        is_active=current_user.is_active,
    )
    db.add(legacy)
    db.commit()
    db.refresh(legacy)
    return legacy
