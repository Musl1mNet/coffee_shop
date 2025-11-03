import random
import string
from typing import List, Optional

from app.interface.user_interface import IUserRepository
from app.schemas.auth import Token
from app.models.enums import UserRole
from fastapi import HTTPException, status

from app.schemas.user import UserCreate
from app.tasks.email import send_verification_email
from app.models.user import User
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_jwt_token,
    verify_password,
    get_password_hash,
)


def generate_code(length=6):
    return ''.join(random.choices(string.digits, k=length))


class UserService:
    def __init__(self, repo: IUserRepository):
        self.repo = repo

    async def list_users(self) -> List[User]:
        return await self.repo.get_all()

    async def get_user(self, user_id: int) -> Optional[User]:
        user = await self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "User not found!")
        return user

    async def create_user(self, user_in: UserCreate) -> User:
        if "@" not in user_in.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid email")
        email_exists = await self.repo.get_by_email(user_in.email)
        if email_exists is None:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail="Email alredy exists.")
        return await self.repo.create(user_in)

    async def update_user(self, user_id: int, user_data: dict) -> Optional[User]:
        result = await self.repo.update(user_id, user_data)

        if result is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "User not found.")
        return result

    async def delete_user(self, user_id: int) -> bool:
        result = await self.repo.delete(user_id)
        if not result:
            raise HTTPException(status.HTTP_404_NOT_FOUND, "User not found.")
        return result

    async def get_by_email(self, email: str) -> Optional[User]:
        user = await self.repo.get_by_email(email)
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        return user
