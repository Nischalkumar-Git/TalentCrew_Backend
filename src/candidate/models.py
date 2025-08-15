from pydantic import BaseModel, EmailStr
from typing import Optional

class CandidateBase(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None

class CandidateCreate(CandidateBase):
    pass

class CandidateUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None

class CandidateOut(CandidateBase):
    id: int

    class Config:
        from_attributes = True