from fastapi import APIRouter

from app.api.dependencies.auth import CurrentUser, DbSession
from app.schemas.match import MatchResponse
from app.services.match_service import MatchService

router = APIRouter(prefix="/matches", tags=["matches"])


@router.get("", response_model=list[MatchResponse])
async def list_matches(current_user: CurrentUser, session: DbSession) -> list[MatchResponse]:
    return await MatchService(session).list(current_user.id)


@router.post("/refresh", response_model=list[MatchResponse])
async def refresh_matches(current_user: CurrentUser, session: DbSession) -> list[MatchResponse]:
    return await MatchService(session).refresh(current_user.id)
