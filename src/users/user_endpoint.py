from fastapi import APIRouter, status
from uuid import UUID
from . import models
from . import service

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/me", response_model=models.UserResponse)
def get_current_user(current_user):
    user = service.get_user_by_id(current_user)
    return user
