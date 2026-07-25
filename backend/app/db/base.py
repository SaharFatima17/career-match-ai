"""Alembic metadata import point."""
from app.models import Job, Match, Profile, User  # noqa: F401
from app.models.base import Base

target_metadata = Base.metadata
