
from datetime import datetime, timezone

from sqlalchemy import (
    DateTime,
    Float,
    ForeignKey,
    Integer,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Reconstruction(Base):
    """Stores AI-assisted historical environment reconstructions."""

    __tablename__ = "reconstructions"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
        index=True,
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    historical_period: Mapped[str | None] = mapped_column(
        String(150),
        nullable=True,
    )

    reconstruction_type: Mapped[str] = mapped_column(
        String(100),
        default="historical_environment",
        nullable=False,
    )

    model_url: Mapped[str | None] = mapped_column(
        String(1000),
        nullable=True,
    )

    preview_image_url: Mapped[str | None] = mapped_column(
        String(1000),
        nullable=True,
    )

    confidence_score: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    evidence_summary: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    historical_site_id: Mapped[int] = mapped_column(
        ForeignKey("historical_sites.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    created_by: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    historical_site = relationship("HistoricalSite")
    creator = relationship("User")

    def __repr__(self) -> str:
        return (
            f"<Reconstruction(id={self.id}, "
            f"title='{self.title}')>"
        )
