from fastapi import FastAPI
from src.auth.controller import router as auth_router
from src.users.user_endpoint import router as users_router
from src.candidate.candidate_endpoint import router as candidate_router
from src.database.core import get_db

def register_routes(app: FastAPI):
    app.include_router(auth_router)
    app.include_router(users_router)
    app.include_router(candidate_router)