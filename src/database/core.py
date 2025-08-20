from typing import Annotated
from fastapi import Request
import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
MONGO_DB = os.getenv("MONGO_DB", "admin")

async def init_mongo(app):
    if not MONGO_URL:
        raise RuntimeError("MONGO_URL environment variable is not set.")

    client = AsyncIOMotorClient(MONGO_URL)
    print(f"Connecting to MongoDB at {MONGO_URL}")
    app.state.mongo_client = client
    app.state.db = client[MONGO_DB]
    print(f"Connected to database: {MONGO_DB}")
    return app.state.db

async def close_mongo(app):
    client = getattr(app.state, "mongo_client", None)
    if client:
        client.close()

async def get_db(request: Request):
    """
    Retrieve the database instance from the application state.
    """
    db = getattr(request.app.state, "db", None)
    if db is None:
        raise RuntimeError("Database not initialized.")
    return db