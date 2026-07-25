from uuid import UUID

from pydantic import BaseModel, Field


class JobCreateRequest(BaseModel):
    title: str = Field(min_length=2, max_length=200)
    company: str = Field(min_length=2, max_length=200)
    location: str = Field(min_length=2, max_length=160)
    employment_type: str = Field(min_length=2, max_length=40)
    description: str = Field(min_length=50, max_length=20000)
    required_skills: list[str] = Field(default_factory=list, max_length=100)
    salary_min: int | None = Field(default=None, ge=0)
    salary_max: int | None = Field(default=None, ge=0)


class JobResponse(JobCreateRequest):
    id: UUID
    is_active: bool
    model_config = {"from_attributes": True}
