
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ArtifactBase(BaseModel):
    """Common archaeological artifact fields."""

    name: str = Field(
        min_length=2,
        max_length=255,
    )

    artifact_type: str = Field(
        min_length=2,
        max_length=100,
    )

    description: str | None = None

    material: str | None = Field(
        default=None,
        max_length=150,
    )

    estimated_age: str | None = Field(
        default=None,
        max_length=150,
    )

    image_url: str | None = Field(
        default=None,
        max_length=1000,
    )


class ArtifactCreate(ArtifactBase):
    """Schema for creating an archaeological artifact."""

    historical_site_id: int = Field(
        gt=0,
    )


class ArtifactUpdate(BaseModel):
    """Schema for updating an archaeological artifact."""

    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=255,
    )

    artifact_type: str | None = Field(
        default=None,
        min_length=2,
        max_length=100,
    )

    description: str | None = None

    material: str | None = Field(
        default=None,
        max_length=150,
    )

    estimated_age: str | None = Field(
        default=None,
        max_length=150,
    )

    image_url: str | None = Field(
        default=None,
        max_length=1000,
    )

    historical_site_id: int | None = Field(
        default=None,
        gt=0,
    )


class ArtifactResponse(ArtifactBase):
    """Artifact response returned by the API."""

    id: int
    historical_site_id: int
    created_by: int
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )
