
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import __version__
from app.api.v1.router import api_router
from app.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage application startup and shutdown."""
    yield


app = FastAPI(
    title=settings.APP_NAME,
    version=__version__,
    description=(
        "ORIGIN is an AI-powered digital archaeology platform "
        "for historical research, evidence analysis, and "
        "digital reconstruction."
    ),
    debug=settings.DEBUG,
    lifespan=lifespan,
)

app.include_router(
    api_router,
    prefix="/api/v1",
)


@app.get("/", tags=["System"])
def root():
    """Return basic platform information."""
    return {
        "name": settings.APP_NAME,
        "version": __version__,
        "status": "running",
        "message": "Welcome to the ORIGIN API.",
    }


@app.get("/health", tags=["System"])
def health_check():
    """Return the API health status."""
    return {
        "status": "healthy",
        "application": settings.APP_NAME,
    }
