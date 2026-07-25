from uuid import UUID

from pydantic import BaseModel, Field

from app.schemas.job import JobResponse


class MatchResponse(BaseModel):
    id: UUID
    score: float = Field(ge=0, le=100)
    ranking: int
    skill_overlap: list[str]
    missing_skills: list[str]
    explanation: str
    job: JobResponse
