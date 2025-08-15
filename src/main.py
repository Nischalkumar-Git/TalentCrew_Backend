from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from contextlib import asynccontextmanager
from src.api import register_routes
from .logging import configure_logging, LogLevels
from .database.core import get_db, client


configure_logging(LogLevels.info)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan context manager to handle startup and shutdown events.
    """
    # Startup: Initialize database connection
    app.state.db = await get_db()
    print("Database connection initialized.")
    yield
    # Shutdown: Close database connection
    client.close()
    print("Database connection closed.")

app = FastAPI(
    title="TalentCrew Backend API",
    description="API for managing TalentCrew backend operations",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

register_routes(app)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)