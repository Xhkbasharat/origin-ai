
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database import Base, engine
from app import models


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application startup and shutdown."""
    Base.metadata.create_all(bind=engine)
    yield
    engine.dispose()


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=(
        "AI-powered digital archaeology platform for historical "
        "research, evidence analysis, and digital reconstruction."
    ),
    debug=settings.DEBUG,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)


@app.get("/", tags=["System"])
def root():
    """Return API welcome information."""
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "message": "Welcome to ORIGIN API",
        "status": "operational",
        "docs": "/docs",
    }


@app.get("/health", tags=["System"])
def health_check():
    """Check API availability."""
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
    }


@app.get("/api/status", tags=["System"])
def api_status():
    """Return basic API status."""
    return {
        "api": "ORIGIN",
        "status": "running",
        "environment": settings.ENVIRONMENT,
    }
