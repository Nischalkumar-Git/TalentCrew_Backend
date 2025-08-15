from fastapi import APIRouter, Depends, Request
from starlette import status
from . import  models
from . import service
from ..rate_limiter import limiter

router = APIRouter(
    prefix='/auth',
    tags=['auth']
)


@router.post("/login", status_code=status.HTTP_201_CREATED)
@limiter.limit("5/hour")
async def login(request: Request):
    # Implement your login logic here
    return {"message": "Login endpoint"}

