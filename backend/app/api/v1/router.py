
from fastapi import APIRouter

from app.api.v1.endpoints import auth, sites


api_router = APIRouter()

# Authentication routes
api_router.include_router(
    auth.router,
)

# Historical archaeology site routes
api_router.include_router(
    sites.router,
)
