from fastapi import APIRouter, HTTPException, Request, status
from uuid import UUID
from typing import List
from . import service, models
from src.database.core import get_db

router = APIRouter(prefix="/candidates", tags=["candidates"])

@router.post("/", response_model=models.CandidateResponse, status_code=status.HTTP_201_CREATED)
async def create_candidate(candidate: models.CandidateCreate, request: Request):
    try:
        new_candidate = await service.create_candidate(candidate, request)
        return candidate
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.get("/{candidate_id}")
async def get_candidate(candidate_id: UUID, request: Request):
    try:
        candidate = await service.get_candidate_by_id(candidate_id, request)
        return candidate
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.get("/")
async def get_all_candidates(request: Request):
    try:
        candidates = await service.get_all_candidates(request)
        return candidates
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.put("/{candidate_id}", response_model=dict)
async def update_candidate(candidate_id: UUID, candidate: models.CandidateUpdate, request: Request):
    """
    Endpoint to update an existing candidate with only the provided fields.
    """
    try:
        updated_candidate = await service.update_candidate(str(candidate_id), candidate.dict(exclude_unset=True), request)
        return updated_candidate
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@router.delete("/{candidate_id}", status_code=status.HTTP_200_OK)
async def delete_candidate(candidate_id: UUID, request: Request):
    """
    Endpoint to delete a candidate by their ID.
    """
    try:
        result = await service.delete_candidate(str(candidate_id), request)
        if result is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Candidate not found")
        return {"detail": "Candidate deleted successfully"}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))