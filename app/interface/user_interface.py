from abc import ABC, abstractmethod
from typing import List, Optional
from app.models.user import User
from app.schemas.user import UserCreate


class IUserRepository(ABC):
    @abstractmethod
    async def get_all(self) -> List[User]:
        """Get all user"""
        pass

    @abstractmethod
    async def get_by_id(self, user_id: int) -> Optional[User]:
        """Get user by id"""
        pass

    @abstractmethod
    async def first(self, **kwargs) -> Optional[User]:
        """Return the first user in the users table"""
        pass

    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email"""
        pass

    @abstractmethod
    async def create(self, user_in: UserCreate) -> User:
        """Created user"""
        pass

    @abstractmethod
    async def update(self, user_id: int, update_data: dict) -> Optional[User]:
        """Update: only given fields changed."""
        pass

    @abstractmethod
    async def delete(self, user_id: int) -> bool:
        """Deleted user. if successfully deleted return True."""
        pass

    @abstractmethod
    async def check_email(self, email: str) -> bool:
        """Checked user email. if the email exist return True."""
        pass

    async def bulk_delete(self, users: List[User]) -> bool:
        """Delete multiple users."""
        pass

    async def filters(self, **kwargs) -> Optional[List[User]]:
        """Filter users dynamically. Example: filters(role='admin', is_active=True)"""
        pass
