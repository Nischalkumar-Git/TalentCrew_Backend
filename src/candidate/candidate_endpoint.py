from fastapi import APIRouter, HTTPException, Depends
from typing import List
from . import service, models

router = APIRouter(prefix="/candidates", tags=["candidates"])

@router.post("/", response_model=models.CandidateOut)
def create_candidate(candidate: models.CandidateCreate):
    return service.create_candidate(candidate)

@router.get("/", response_model=List[models.CandidateOut])
def list_candidates():
    return service.get_all_candidates()

@router.get("/{candidate_id}", response_model=models.CandidateOut)
def get_candidate(candidate_id: int):
    candidate = service.get_candidate_by_id(candidate_id)
    if not candidate:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return candidate

@router.put("/{candidate_id}", response_model=models.CandidateOut)
def update_candidate(candidate_id: int, candidate: models.CandidateUpdate):
    updated = service.update_candidate(candidate_id, candidate)
    if not updated:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return updated

@router.delete("/{candidate_id}")
def delete_candidate(candidate_id: int):
    deleted = service.delete_candidate(candidate_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return {"detail": "Candidate deleted"}