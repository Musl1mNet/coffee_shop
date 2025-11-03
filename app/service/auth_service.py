import random
import string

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


class AuthService:
    def __init__(self, user_repo: IUserRepository):
        self.user_repo = user_repo

    async def authenticate_user(self, email: str, password: str) -> Token:
        user = await self.user_repo.get_by_email(email)
        if not user or not verify_password(password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
        data = {"sub": str(user.id), "role": user.role}
        return Token(
            access_token=create_access_token(data),
            refresh_token=create_refresh_token(data)
        )

    async def register_user(self, user: UserCreate):
        user_exists = await self.user_repo.check_email(user.email)
        if user_exists:
            raise HTTPException(status_code=400, detail="Email already exists")

        code = generate_code()
        try:
            user = await self.user_repo.create(user)
            user = await self.user_repo.update(user.id, {"verification_code": code})
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

        print(user.email, code)
        send_verification_email.delay(user.email, code)
        return user

    async def create_admin_user(self, user_data: dict):
        user_exists = await self.user_repo.check_email(user_data.get("email", ""))
        if user_exists:
            raise HTTPException(status_code=400, detail="Email already exists")

        try:
            user_data = UserCreate(**user_data)
            user = await self.user_repo.create(user_data)
            user = await self.user_repo.update(user.id, {"is_verified": True, "role": UserRole.ADMIN})
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
        return True

    async def verify_user(self, email: str, code: str):
        user = await self.user_repo.get_by_email(email)
        if user and user.verification_code == code:
            data = {
                "is_verified": True,
                "verification_code": None
            }
            user = await self.user_repo.update(user.id, data)
            return user
        return None

    async def get_user_from_token(self, token: str) -> User:
        credentials_exception = HTTPException(
            status_code=401,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

        try:
            user_id = decode_jwt_token(token)
        except Exception:
            raise credentials_exception

        user = await self.user_repo.get_by_id(user_id)
        if user is None:
            raise credentials_exception

        return user
