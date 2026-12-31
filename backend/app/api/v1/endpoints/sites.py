
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.dependencies import CurrentUser
from app.database import get_db
from app.models.historical_site import HistoricalSite
from app.schemas.site import (
    HistoricalSiteCreate,
    HistoricalSiteResponse,
    HistoricalSiteUpdate,
)

router = APIRouter(
    prefix="/sites",
    tags=["Historical Sites"],
)


@router.post(
    "/",
    response_model=HistoricalSiteResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_site(
    site_data: HistoricalSiteCreate,
    db: Annotated[Session, Depends(get_db)],
    current_user: CurrentUser,
):
    """Create a new archaeological site."""

    site = HistoricalSite(
        **site_data.model_dump(),
        created_by=current_user.id,
    )

    db.add(site)
    db.commit()
    db.refresh(site)

    return site


@router.get(
    "/",
    response_model=list[HistoricalSiteResponse],
)
def get_sites(
    db: Annotated[Session, Depends(get_db)],
    current_user: CurrentUser,
):
    """Get all sites belonging to the authenticated researcher."""

    statement = (
        select(HistoricalSite)
        .where(HistoricalSite.created_by == current_user.id)
        .order_by(HistoricalSite.created_at.desc())
    )

    return db.scalars(statement).all()


@router.get(
    "/{site_id}",
    response_model=HistoricalSiteResponse,
)
def get_site(
    site_id: int,
    db: Annotated[Session, Depends(get_db)],
    current_user: CurrentUser,
):
    """Get one archaeological site."""

    site = db.scalar(
        select(HistoricalSite).where(
            HistoricalSite.id == site_id,
            HistoricalSite.created_by == current_user.id,
        )
    )

    if site is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Historical site not found.",
        )

    return site


@router.patch(
    "/{site_id}",
    response_model=HistoricalSiteResponse,
)
def update_site(
    site_id: int,
    site_data: HistoricalSiteUpdate,
    db: Annotated[Session, Depends(get_db)],
    current_user: CurrentUser,
):
    """Update an archaeological site."""

    site = db.scalar(
        select(HistoricalSite).where(
            HistoricalSite.id == site_id,
            HistoricalSite.created_by == current_user.id,
        )
    )

    if site is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Historical site not found.",
        )

    updates = site_data.model_dump(exclude_unset=True)

    for field, value in updates.items():
        setattr(site, field, value)

    db.commit()
    db.refresh(site)

    return site


@router.delete(
    "/{site_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_site(
    site_id: int,
    db: Annotated[Session, Depends(get_db)],
    current_user: CurrentUser,
):
    """Delete an archaeological site."""

    site = db.scalar(
        select(HistoricalSite).where(
            HistoricalSite.id == site_id,
            HistoricalSite.created_by == current_user.id,
        )
    )

    if site is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Historical site not found.",
        )

    db.delete(site)
    db.commit()

    return None
