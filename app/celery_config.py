from celery import Celery
from celery.schedules import crontab
from app.core.config import settings
from app.tasks.email import send_verification_email
from app.tasks.periodic import cleanup_unverified_users_task
celery = Celery(
    "coffee_app",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_BACKEND_URL,
)
# Set configuration from settings module or directly if needed
celery.conf.update(
    task_serializer="json",
    accept_content=["json"],  # Ignore other content
    result_serializer="json",
    timezone="UTC",  # Change to your timezone if needed
    enable_utc=True,
)

# Automatically discover tasks from these modules
celery.autodiscover_tasks([
    "app.tasks",
])

celery.conf.beat_schedule = {
    "cleanup-unverified-users-every-2-days": {
        "task": "tasks.periodic.cleanup_unverified_users_task",
        # Every 2 days at midnight
        "schedule": crontab(hour=0, minute=0, day_of_month='1-31/2'),
    }
}
