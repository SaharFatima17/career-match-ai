from pydantic import BaseModel, Field


class ProfileUpsertRequest(BaseModel):
    headline: str | None = Field(default=None, max_length=200)
    years_experience: int = Field(default=0, ge=0, le=80)
    skills: list[str] = Field(default_factory=list, max_length=100)
    preferences: dict[str, object] = Field(default_factory=dict)
    summary: str | None = Field(default=None, max_length=5000)


class ProfileResponse(ProfileUpsertRequest):
    model_config = {"from_attributes": True}
