from uuid import uuid4
from fastapi import HTTPException, Request
from . import models
from src.database.core import get_db
import logging
from fastapi.responses import JSONResponse

async def create_user(user: models.UserCreate, request: Request) -> dict:
    """
    Create a new user in the database with optional flags.
    """
    db = await get_db(request)
    user_data = {
        "id": str(uuid4()),  # Generate a unique UUID for the user
        "email": user.email,
        "password": user.password,  # Ideally, hash the password before storing it
        "flags":  user.flags or []  # Add flags dynamically
    }

    try:
        # Insert the user data into the Users collection
        result = await db["Users"].insert_one(user_data)
        logging.info(f"Successfully created user with email: {user.email}")
        
        # Return the created user data including flags
        return {
            "id": user_data["id"],
            "email": user_data["email"],
            "flags": user_data["flags"]
        }
    except Exception as e:
        logging.error(f"Error creating user: {e}")
        raise HTTPException(status_code=500, detail="Failed to create user")

async def get_user_by_id(user_id: str, request: Request) -> dict:
    """
    Retrieve a user by their ID from the database, including flags.
    """
    db = await get_db(request)

    try:
        # Find the user in the Users collection
        user = await db["Users"].find_one({"id": user_id})
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        # Return the user data including flags
        return {
            "id": user["id"],
            "email": user["email"],
            "flags": user.get("flags", [])
        }
    except Exception as e:
        logging.error(f"Error retrieving user by ID: {e}")
        raise HTTPException(status_code=500, detail="Failed to retrieve user")

async def get_all_users(request: Request) -> list[dict]:
    """
    Retrieve all users from the database, including flags.
    """
    db = await get_db(request)

    try:
        # Fetch all users from the Users collection
        users = await db["Users"].find().to_list(length=None)
        return [
            {
                "id": user["id"],
                "email": user["email"],
                "flags": user.get("flags", [])
            } for user in users
        ]
    except Exception as e:
        logging.error(f"Error retrieving all users: {e}")
        raise HTTPException(status_code=500, detail="Failed to retrieve users")

async def update_user(user_id: str, user_data: dict, request: Request) -> dict:
    """
    Update an existing user in the database with only the provided fields.
    """
    db = await get_db(request)

    try:
        # Prepare the update data dynamically based on the provided fields
        update_data = {key: value for key, value in user_data.items() if value is not None}

        if not update_data:
            raise HTTPException(status_code=400, detail="No valid fields provided for update")

        result = await db["Users"].update_one(
            {"id": user_id},
            {"$set": update_data}
        )
        
        if result.modified_count == 0:
            raise HTTPException(status_code=404, detail="User not found or no changes made")
        
        logging.info(f"Successfully updated user with ID: {user_id}")
        updated_user = await db["Users"].find_one({"id": user_id})
        return {
            "id": updated_user["id"],
            "email": updated_user["email"],
            "flags": updated_user.get("flags", [])
        }
    except Exception as e:
        logging.error(f"Error updating user: {e}")
        raise HTTPException(status_code=500, detail="Failed to update user")
    
async def delete_user(user_id: str, request: Request) -> JSONResponse:
    """
    Delete a user from the database by their ID.
    """
    db = await get_db(request)

    try:
        # Delete the user from the Users collection
        result = await db["Users"].delete_one({"id": user_id})
        
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="User not found")
        
        logging.info(f"Successfully deleted user with ID: {user_id}")
        return JSONResponse(content={"detail": "User deleted successfully"}, status_code=200)
    except Exception as e:
        logging.error(f"Error deleting user: {e}")
        raise HTTPException(status_code=500, detail="Failed to delete user")

