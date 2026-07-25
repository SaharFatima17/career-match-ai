from fastapi import APIRouter, HTTPException, status

from app.api.dependencies.auth import CurrentUser, DbSession
from app.schemas.profile import ProfileResponse, ProfileUpsertRequest
from app.services.profile_service import ProfileService

router = APIRouter(prefix="/profile", tags=["profile"])


@router.get("/me", response_model=ProfileResponse)
async def get_my_profile(current_user: CurrentUser, session: DbSession) -> ProfileResponse:
    profile = await ProfileService(session).get(current_user.id)
    if profile is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Profile not found")
    return profile


@router.put("/me", response_model=ProfileResponse)
async def update_my_profile(payload: ProfileUpsertRequest, current_user: CurrentUser, session: DbSession) -> ProfileResponse:
    return await ProfileService(session).upsert(current_user.id, payload)
