from app.db.database import get_session
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, user
from app.core.config import settings
from app.models.enums import UserRole
from app.repository.user_repository import UserRepository
from app.service.auth_service import AuthService
app = FastAPI(
    docs_url="/swagger",
    redoc_url="/redocs",
    title=settings.PROJECT_NAME
)
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(user.router, prefix="", tags=["User Management"])


@app.on_event("startup")
async def startup():
    async for db in get_session():

        # Create admin user if not exists
        admin_data = {
            "email": settings.ADMIN_EMAIL,
            "password": settings.ADMIN_PASS
        }
        user_repo = UserRepository(db)
        service = AuthService(user_repo)
        user = await user_repo.first(role=UserRole.ADMIN)
        if not user:
            await service.create_admin_user(admin_data)
