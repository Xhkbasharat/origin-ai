
from fastapi import APIRouter

from app.api.v1.endpoints import (
    artifacts,
    auth,
    sites,
)


api_router = APIRouter()


# Authentication API
api_router.include_router(
    auth.router,
)


# Historical Sites API
api_router.include_router(
    sites.router,
)


# Archaeological Artifacts API
api_router.include_router(
    artifacts.router,
)
