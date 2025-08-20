from fastapi import APIRouter, Depends, HTTPException, Request
from starlette import status
from . import  models
from . import service
from ..rate_limiter import limiter
from ..database.core import get_db

router = APIRouter(
    prefix='/auth',
    tags=['auth']
)


@router.post("/login", status_code=status.HTTP_201_CREATED)
@limiter.limit("5/hour")
async def login(request: Request):
    # Implement your login logic here
    return {"message": "Login endpoint"}

@router.get("/collections")
async def get_collections(db=Depends(get_db)):
    """
    Endpoint to fetch and return MongoDB collections data.
    """
    try:
        collections = await db.list_collection_names()
        return {
            "status": "success",
            "collections": collections
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching collections: {str(e)}")
