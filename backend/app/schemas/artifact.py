
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ArtifactBase(BaseModel):
    """Common archaeological artifact fields."""

    name: str = Field(
        min_length=2,
        max_length=255,
    )

    description: str | None = None

    artifact_type: str | None = Field(
        default=None,
        max_length=150,
    )

    material: str | None = Field(
        default=None,
        max_length=150,
    )

    historical_period: str | None = Field(
        default=None,
        max_length=150,
    )

    origin_location: str | None = Field(
        default=None,
        max_length=255,
    )

    discovery_year: int | None = None


class ArtifactCreate(ArtifactBase):
    """Schema for creating an artifact."""

    pass


class ArtifactUpdate(BaseModel):
    """Schema for updating an artifact."""

    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=255,
    )

    description: str | None = None

    artifact_type: str | None = Field(
        default=None,
        max_length=150,
    )

    material: str | None = Field(
        default=None,
        max_length=150,
    )

    historical_period: str | None = Field(
        default=None,
        max_length=150,
    )

    origin_location: str | None = Field(
        default=None,
        max_length=255,
    )

    discovery_year: int | None = None


class ArtifactResponse(ArtifactBase):
    """Artifact response returned by the API."""

    id: int
    created_by: int
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True,
    )
