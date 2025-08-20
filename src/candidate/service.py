from fastapi import HTTPException, Request
from uuid import uuid4
from . import models
from src.database.core import get_db
import logging
from fastapi.responses import JSONResponse

async def create_candidate(candidate: models.CandidateCreate, request: Request) -> dict:
    db = await get_db(request)
    candidate_data = {
        id: str(uuid4()),  # Generate a unique UUID for the candidate
        "email": candidate.email,
        "password": candidate.password,  # Ideally, hash the password before storing it
        "flags": candidate.flags or []  # Add flags dynamically
    }

    try:
        result = await db["Canditate"].insert_one(candidate_data)
        logging.info(f"Successfully created candidate with email: {candidate.email}")

        return {
            "id": candidate_data["id"],
            "email": candidate_data["email"],
            "flags": candidate_data["flags"]
        }
    except Exception as e:
        logging.error(f"Error creating candidate: {e}")
        raise HTTPException(status_code=500, detail="Failed to create candidate")

async def get_candidate_by_id(candidate_id: str, request: Request) -> dict:

    db = await get_db(request)

    try:
        candidate = await db["Canditate"].find_one({"id": candidate_id})
        if not candidate:
            raise HTTPException(status_code=404, detail="Candidate not found")

        return {
            "id": candidate["id"],
            "email": candidate["email"],
            "flags": candidate.get("flags", [])
        }
    except Exception as e:
        logging.error(f"Error retrieving candidate by ID: {e}")
        raise HTTPException(status_code=500, detail="Failed to retrieve candidate")

async def get_all_candidates(request: Request) -> list[dict]:
    # Implement logic to fetch all candidates
    db = await get_db(request)

    try:
        candidates = await db["Canditate"].find().to_list(length=None)
        return [
            {
                "id": candidate["id"],
                "email": candidate["email"],
                "flags": candidate.get("flags", [])
            } for candidate in candidates
        ]
    except Exception as e:
        logging.error(f"Error retrieving all candidates: {e}")
        raise HTTPException(status_code=500, detail="Failed to retrieve candidates")

async def update_candidate(candidate_id: str, candidate_data: dict, request: Request) -> dict:
    # Implement logic to update candidate
    db = await get_db(request)

    try:
        update_candidate = {key: value for key, value in candidate_data.items() if value is not None}

        if not update_candidate:
            raise HTTPException(status_code=400, detail="No valids fields to update")
        result = await db["Canditate"].update_one(
            {"id": candidate_id},
            {"$set": update_candidate},
        )
        if result.modified_count == 0:
            raise HTTPException(status_code=404, detail="Candidate not found or no changes made")
        
        logging.info(f"Successfully updated candidate with ID: {candidate_id}")
        updated_candidate = await db["Canditate"].find_one({"id": candidate_id})
        return {
            "id": updated_candidate["id"],
            "email": updated_candidate["email"],
            "flags": updated_candidate.get("flags", [])
        }
    except Exception as e:
        logging.error(f"Error updating candidate: {e}")
        raise HTTPException(status_code=500, detail="Failed to update candidate")

async def delete_candidate(candidate_id: str, request: Request) -> JSONResponse:
    # Implement logic to delete candidate
    db = await get_db(request)

    try:
        result = await db["Canditate"].delete_one({"id": candidate_id})
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Candidate not found")

        logging.info(f"Successfully deleted candidate with ID: {candidate_id}")
        return JSONResponse(status_code=200, content={"detail": "Candidate deleted successfully"})
    except Exception as e:
        logging.error(f"Error deleting candidate: {e}")
        raise HTTPException(status_code=500, detail="Failed to delete candidate")