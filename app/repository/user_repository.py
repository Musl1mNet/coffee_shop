from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import exists, select
from typing import List, Optional
from app.models.user import User
from app.repository.base import apply_filters
from app.schemas.user import UserCreate
from app.interface.user_interface import IUserRepository
from app.core.security import get_password_hash


class UserRepository(IUserRepository):
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> List[User]:
        result = await self.db.execute(select(User))
        return result.scalars().all()

    async def get_by_id(self, user_id: int) -> Optional[User]:
        result = await self.db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()

    async def first(self, **kwargs) -> Optional[User]:
        """Return the first user in the users table"""
        query = select(User)
        expressions = apply_filters(User, kwargs)
        for expr in expressions:
            query = query.where(expr)
        result = await self.db.execute(query.order_by(User.id).limit(1))
        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> Optional[User]:
        result = await self.db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()

    async def create(self, user_in: UserCreate) -> User:
        hashed_password = get_password_hash(user_in.password)

        user_data = user_in.model_dump(exclude_unset=True)
        user_data["password"] = hashed_password

        user = User(**user_data)
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def update(self, user_id: int, update_data: dict) -> Optional[User]:
        user = await self.get_by_id(user_id)
        if not user:
            return None

        for key, value in update_data.items():
            if hasattr(user, key):
                setattr(user, key, value)

        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def delete(self, user_id: int) -> bool:
        user = await self.get_by_id(user_id)
        if not user:
            return False

        await self.db.delete(user)
        await self.db.commit()
        return True

    async def check_email(self, email: str) -> bool:
        query = select(exists().where(User.email == email))
        result = await self.db.execute(query)
        return result.scalar()

    async def bulk_delete(self, users: List[User]) -> bool:
        try:
            for user in users:
                await self.db.delete(user)
            await self.db.commit()
            return True
        except:
            await self.db.rollback()
            return False

    async def filters(self, **kwargs) -> List[User]:
        query = select(User)
        expressions = apply_filters(User, kwargs)
        for expr in expressions:
            query = query.where(expr)
        result = await self.db.execute(query)
        return result.scalars().all()
