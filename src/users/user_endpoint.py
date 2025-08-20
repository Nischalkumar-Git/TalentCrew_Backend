from fastapi import APIRouter, HTTPException, Request, status
from uuid import UUID

from src.database.core import get_db
from . import models
from . import service

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.post("/create", response_model=models.UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user: models.UserCreate, request: Request):
    """
    Endpoint to create a new user.
    """
    try:
        new_user = await service.create_user(user, request)
        return new_user
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))  
    
@router.get("/{user_id}")
async def get_user(user_id: UUID, request: Request):
    try:
        user = await service.get_user_by_id(str(user_id), request)
        return user
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.get("/")
async def get_all_users(request: Request):
    try:
        users = await service.get_all_users(request)
        return users
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    
@router.put("/{user_id}", response_model=dict)
async def update_user(user_id: UUID, user: models.UserUpdate, request: Request):
    """
    Endpoint to update an existing user with only the provided fields.
    """
    try:
        updated_user = await service.update_user(str(user_id), user.dict(exclude_unset=True), request)
        return updated_user
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    
@router.delete("/{user_id}", status_code=status.HTTP_200_OK)
async def delete_user(user_id: UUID, request: Request):
    """
    Endpoint to delete a user by ID.
    """
    try:
        await service.delete_user(str(user_id), request)
        return {"detail": "User deleted successfully"}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    