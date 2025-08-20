from pydantic import BaseModel, EmailStr
from uuid import UUID
from datetime import datetime

class CandidateResponse(BaseModel):
    id: str
    email: EmailStr
    flags: list[dict] | None = None

class CandidateCreate(BaseModel):
    email: EmailStr
    password: str
    flags: list[dict] | None = None

class CandidateUpdate(BaseModel):
    email: str | None = None
    password: str | None = None
    flags: list[dict] | None = None