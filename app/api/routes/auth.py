from fastapi import Depends, HTTPException, APIRouter, status
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import OAuth2PasswordRequestForm
from app.deps.deps import get_auth_service
from app.service.auth_service import AuthService
from app.core.security import get_tokens
from app.models import User
from app.schemas.user import UserCreate
from app.schemas.auth import RefreshToken, ResponseMessage, UserVerify, Token
router = APIRouter()


@router.post("/singup", response_model=ResponseMessage, summary="Register new user")
async def register_view(user_data: UserCreate, service: AuthService = Depends(get_auth_service)):
    try:
        await service.register_user(user_data)
    except Exception as e:
        raise HTTPException(status.HTTP_400_BAD_REQUEST, str(e))
    return ResponseMessage(message="Successfully registred", status=status.HTTP_200_OK)


@router.post("/login", response_model=Token, summary="Login existing user")
async def login_view(form_data: OAuth2PasswordRequestForm = Depends(), service: AuthService = Depends(get_auth_service)):
    token = await service.authenticate_user(form_data.username, form_data.password)
    return token


@router.post("/verify", response_model=ResponseMessage)
async def verify_view(user_data: UserVerify, service: AuthService = Depends(get_auth_service)):
    result = await service.verify_user(user_data.email, user_data.code)
    if result is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                            detail="Email or code is incorrect!")
    return ResponseMessage(message="Successfully verified!", status=status.HTTP_200_OK)


@router.post("/refresh", response_model=Token)
async def refresh_view(data: RefreshToken, service: AuthService = Depends(get_auth_service)):
    user = await service.get_user_from_token(data.refresh_token)
    if user is not None:
        token = get_tokens(data={"sub": str(user.id), "role": user.role})
        return token
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid token!")
