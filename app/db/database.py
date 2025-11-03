from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base
from app.core.config import settings

Base = declarative_base()

# Create async engine
engine = create_async_engine(settings.DATABASE_URL, echo=True)

# Session maker
async_session = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)
# Init DB (create tables)
async def create_db_and_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Dependency to get a DB session
async def get_session():
    async with async_session() as session:
        yield session

