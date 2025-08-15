from uuid import UUID
from . import models
from src.exceptions import UserNotFoundError
import logging

def get_user_by_id(user_id: UUID) -> models.UserResponse:
    # Example user data, replace with actual DB lookup
    user = models.UserResponse(
        id=user_id,
        email="user123@example.com"
    )
    logging.info(f"Successfully retrieved user with ID: {user_id}")
    return user
