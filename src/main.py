from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from contextlib import asynccontextmanager
from src.api import register_routes
from .logging import configure_logging, LogLevels
from .database.core import init_mongo, close_mongo
from dotenv import load_dotenv

load_dotenv()

configure_logging(LogLevels.info)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan context manager to handle startup and shutdown events.
    """
    # Startup: Initialize database connection
    app.state.db = await init_mongo(app)
    print("Database connection initialized.")
    yield
    # Shutdown: Close database connection
    await close_mongo(app)
    print("Database connection closed.")

app = FastAPI(
    title="TalentCrew Backend API",
    description="API for managing TalentCrew backend operations",
    version="2.0.0",
    lifespan=lifespan
)

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register all routers from app.py
register_routes(app)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)