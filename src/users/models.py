from pydantic import BaseModel, EmailStr
from uuid import UUID
from datetime import datetime


class UserResponse(BaseModel):
    id: str
    email: EmailStr
    flags: list[dict] | None = None

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    flags: list[dict] | None = None

class UserUpdate(BaseModel):
    email: str | None = None
    password: str | None = None
    flags: list[dict] | None = None
