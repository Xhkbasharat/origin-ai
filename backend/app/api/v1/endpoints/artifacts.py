
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.dependencies import CurrentUser
from app.database import get_db
from app.models.artifact import Artifact
from app.models.historical_site import HistoricalSite
from app.schemas.artifact import (
    ArtifactCreate,
    ArtifactResponse,
    ArtifactUpdate,
)

router = APIRouter(
    prefix="/artifacts",
    tags=["Archaeological Artifacts"],
)


def get_owned_site(
    site_id: int,
    db: Session,
    user_id: int,
) -> HistoricalSite:
    """Verify that a historical site belongs to the researcher."""

    site = db.scalar(
        select(HistoricalSite).where(
            HistoricalSite.id == site_id,
            HistoricalSite.created_by == user_id,
        )
    )

    if site is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Historical site not found.",
        )

    return site


def get_owned_artifact(
    artifact_id: int,
    db: Session,
    user_id: int,
) -> Artifact:
    """Retrieve an artifact belonging to the researcher."""

    artifact = db.scalar(
        select(Artifact).where(
            Artifact.id == artifact_id,
            Artifact.created_by == user_id,
        )
    )

    if artifact is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artifact not found.",
        )

    return artifact


@router.post(
    "/",
    response_model=ArtifactResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_artifact(
    artifact_data: ArtifactCreate,
    db: Annotated[Session, Depends(get_db)],
    current_user: CurrentUser,
):
    """Create an archaeological artifact."""

    get_owned_site(
        artifact_data.historical_site_id,
        db,
        current_user.id,
    )

    artifact = Artifact(
        **artifact_data.model_dump(),
        created_by=current_user.id,
    )

    db.add(artifact)
    db.commit()
    db.refresh(artifact)

    return artifact


@router.get(
    "/",
    response_model=list[ArtifactResponse],
)
def get_artifacts(
    db: Annotated[Session, Depends(get_db)],
    current_user: CurrentUser,
    site_id: int | None = None,
):
    """List artifacts belonging to the authenticated researcher."""

    statement = select(Artifact).where(
        Artifact.created_by == current_user.id
    )

    if site_id is not None:
        get_owned_site(
            site_id,
            db,
            current_user.id,
        )

        statement = statement.where(
            Artifact.historical_site_id == site_id
        )

    statement = statement.order_by(
        Artifact.created_at.desc()
    )

    return db.scalars(statement).all()


@router.get(
    "/{artifact_id}",
    response_model=ArtifactResponse,
)
def get_artifact(
    artifact_id: int,
    db: Annotated[Session, Depends(get_db)],
    current_user: CurrentUser,
):
    """Retrieve one archaeological artifact."""

    return get_owned_artifact(
        artifact_id,
        db,
        current_user.id,
    )


@router.patch(
    "/{artifact_id}",
    response_model=ArtifactResponse,
)
def update_artifact(
    artifact_id: int,
    artifact_data: ArtifactUpdate,
    db: Annotated[Session, Depends(get_db)],
    current_user: CurrentUser,
):
    """Update an archaeological artifact."""

    artifact = get_owned_artifact(
        artifact_id,
        db,
        current_user.id,
    )

    updates = artifact_data.model_dump(
        exclude_unset=True
    )

    if "historical_site_id" in updates:
        get_owned_site(
            updates["historical_site_id"],
            db,
            current_user.id,
        )

    for field, value in updates.items():
        setattr(artifact, field, value)

    db.commit()
    db.refresh(artifact)

    return artifact


@router.delete(
    "/{artifact_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_artifact(
    artifact_id: int,
    db: Annotated[Session, Depends(get_db)],
    current_user: CurrentUser,
):
    """Delete an archaeological artifact."""

    artifact = get_owned_artifact(
        artifact_id,
        db,
        current_user.id,
    )

    db.delete(artifact)
    db.commit()

    return None
