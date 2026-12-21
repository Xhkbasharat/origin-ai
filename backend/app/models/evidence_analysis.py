
from datetime import datetime, timezone

from sqlalchemy import (
    DateTime,
    ForeignKey,
    Integer,
    JSON,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class EvidenceAnalysis(Base):
    """Stores AI analysis results for historical evidence."""

    __tablename__ = "evidence_analyses"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )

    analysis_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    source_text: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    findings: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )

    evidence_references: Mapped[list | None] = mapped_column(
        JSON,
        nullable=True,
    )

    interpretation: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    uncertainty_notes: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    status: Mapped[str] = mapped_column(
        String(50),
        default="pending_review",
        nullable=False,
    )

    historical_site_id: Mapped[int | None] = mapped_column(
        ForeignKey("historical_sites.id", ondelete="SET NULL"),
        nullable=True,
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
            f"<EvidenceAnalysis(id={self.id}, "
            f"title='{self.title}')>"
        )
