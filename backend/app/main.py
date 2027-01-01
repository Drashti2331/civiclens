import logging
import os

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database import engine
from app.routers import auth      # with the other imports
from app.routers import admin, auth, complaints

load_dotenv()

logger = logging.getLogger(__name__)
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

app = FastAPI(title="CivicLens API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth.router)   # below app.add_middleware(...)
app.include_router(admin.router)   # below the auth router line

app.include_router(complaints.router)   # below the other routers


@app.get("/")
def read_root():
    return {"message": "Welcome to CivicLens API"}


@app.get("/api/health")
def health_check():
    return {"status": "ok"}


@app.get("/api/health/db")
def database_health_check():
    try:
        with engine.connect() as connection:
            version = connection.execute(text("SELECT PostGIS_Version()")).scalar_one()
    except SQLAlchemyError:
        logger.exception("Database check failed")
        raise HTTPException(status_code=503, detail="Database unavailable")
    return {"status": "ok", "postgis": version}