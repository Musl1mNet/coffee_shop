from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", env_file_encoding="utf-8")
    PROJECT_NAME: str = "Coffee Shop Backend"
    DATABASE_URL: str
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # a day
    EMAIL_VERIFICATION_EXPIRE_HOURS: int = 48  # 2 days
    SMTP_USER: str
    SMTP_PASS: str
    SMTP_HOST: str
    SMTP_PORT: int
    FRONTEND_URL: str
    CELERY_BROKER_URL: str
    CELERY_BACKEND_URL: str
    ADMIN_EMAIL: str
    ADMIN_PASS: str

    ADDRESS: str
    WORKING_HOUR: str
    CONTACT_NUMBER: str

    @property
    def sync_database_url(self):
        return self.DATABASE_URL.replace("asyncpg", "psycopg2")


settings = Settings()
