from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.user_repository import UserRepository

from app.exceptions.auth import (
    UserAlreadyExistsError,
    UsernameAlreadyExistsError,
)

from app.models.user import User 

from app.schemas.auth import (
    RegisterRequest,
    AuthResponse,
    UserResponse,
)

from app.core.security import ( 
    hash_password,
    create_access_token,
    create_refresh_token,
)

class AuthService:
    """
    Authentication-related business logic.
    """
     
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository

    async def register(self,data: RegisterRequest,) -> AuthResponse:

        existing_user = await self.user_repository.get_by_email(data.email)

        if existing_user:
            raise UserAlreadyExistsError()

        existing_username = await self.user_repository.get_by_username(
            data.username
        )

        if existing_username:
            raise UsernameAlreadyExistsError()

        hashed_password = hash_password(data.password)

        user = User(
            email=data.email,
            username=data.username,
            hashed_password=hashed_password,
        )

        created_user = await self.user_repository.create(user)

        access_token = create_access_token(
            subject=str(created_user.id)
        )

        refresh_token = create_refresh_token(
            subject=str(created_user.id)
        )

        user_response = UserResponse.model_validate(created_user)

        return AuthResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            user=user_response,
        )