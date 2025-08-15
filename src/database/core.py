from typing import Annotated
from fastapi import Depends
import os
from dotenv import load_dotenv
import motor.motor_asyncio

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
MONGO_DB = os.getenv("MONGO_DB", "appdb")

if not MONGO_URL:
    raise RuntimeError ("MONGO_URL environment variable is not set.")

client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URL)
db = client[MONGO_DB]

async def get_db():
    return db