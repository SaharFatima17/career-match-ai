from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import ConflictError
from app.core.security import create_access_token, hash_password, verify_password
from app.models import User
from app.repositories.user_repository import UserRepository
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse, UserResponse


class AuthService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session
        self.users = UserRepository(session)

    async def register(self, payload: RegisterRequest) -> TokenResponse:
        if await self.users.get_by_email(str(payload.email)):
            raise ConflictError("An account with this email already exists")
        user = await self.users.create(email=str(payload.email), full_name=payload.full_name, password_hash=hash_password(payload.password))
        await self.session.commit()
        return self._token_response(user)

    async def login(self, payload: LoginRequest) -> TokenResponse | None:
        user = await self.users.get_by_email(str(payload.email))
        if user is None or not user.is_active or not verify_password(payload.password, user.password_hash):
            return None
        return self._token_response(user)

    @staticmethod
    def _token_response(user: User) -> TokenResponse:
        return TokenResponse(access_token=create_access_token(str(user.id)), user=UserResponse.model_validate(user))
