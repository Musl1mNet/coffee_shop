from datetime import datetime, timedelta, timezone
from sqlalchemy.ext.asyncio import AsyncSession

from celery import shared_task
from app.db.database import get_session
from app.core.config import settings
from app.repository.user_repository import UserRepository


async def cleanup_unverified_users(db: AsyncSession):
    user_repo = UserRepository(db)
    threshold = datetime.now(
        timezone.utc) - timedelta(hours=settings.EMAIL_VERIFICATION_EXPIRE_HOURS)
    objects = await user_repo.filters(is_verified=False, created_at__gt=threshold)
    await user_repo.bulk_delete(db, objects)


@shared_task
def cleanup_unverified_users_task():
    import asyncio

    async def run_cleanup():
        db = await get_session()
        await cleanup_unverified_users(db)

    asyncio.run(run_cleanup())
