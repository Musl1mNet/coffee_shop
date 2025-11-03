from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_session
from app.repository.user_repository import UserRepository
from app.service.auth_service import AuthService
from app.service.user_service import UserService


async def get_user_repository(db: AsyncSession = Depends(get_session)):
    return UserRepository(db)


async def get_user_service(repo: UserRepository = Depends(get_user_repository)):
    return UserService(repo)


async def get_auth_service(repo: UserRepository = Depends(get_user_repository)):
    return AuthService(repo)
