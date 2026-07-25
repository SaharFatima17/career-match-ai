from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.user_repository import UserRepository
from app.schemas.profile import ProfileResponse, ProfileUpsertRequest


class ProfileService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.users = UserRepository(session)

    async def get(self, user_id: UUID) -> ProfileResponse | None:
        profile = await self.users.get_profile(user_id)
        return ProfileResponse.model_validate(profile) if profile else None

    async def upsert(self, user_id: UUID, payload: ProfileUpsertRequest) -> ProfileResponse:
        profile = await self.users.upsert_profile(user_id, payload.model_dump())
        await self.session.commit()
        return ProfileResponse.model_validate(profile)
