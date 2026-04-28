from datetime import datetime

from pydantic import BaseModel


class AdminLoginRequest(BaseModel):
    username: str
    password: str


class AdminLoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    username: str
    full_name: str


class AdminUserRead(BaseModel):
    id: int
    username: str
    full_name: str
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class AdminOverviewResponse(BaseModel):
    admin: AdminUserRead
    totals: dict[str, int]
    llm: dict
