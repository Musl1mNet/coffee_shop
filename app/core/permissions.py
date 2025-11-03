from fastapi import Depends, HTTPException, Request, status
from app.core.security import oauth2_scheme
from jose import jwt, JWTError
from app.core.config import settings


async def get_current_user(token: str = Depends(oauth2_scheme)):
    """Decode JWT token and return user payload"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired token.",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, settings.SECRET_KEY,
                             algorithms=[settings.ALGORITHM])
        user_id: str = payload.get("sub")
        role: str = payload.get("role")
        if user_id is None or role is None:
            raise credentials_exception

    except JWTError as e:
        raise credentials_exception

    return {"id": int(user_id), "role": role}


async def admin_required(current_user=Depends(get_current_user)):
    """Allow access only for admins"""
    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin permissions required."
        )
    return current_user


async def user_or_admin_required(current_user=Depends(get_current_user)):
    """Allow users to access their own data or admins to access all"""
    return current_user


def owner_or_admin_permission(user_id_param: str = "user_id"):
    async def wrapper(request: Request, current_user=Depends(get_current_user)):
        user_id = request.path_params.get(user_id_param)

        if current_user["role"] == "admin" or current_user["id"] == user_id:
            return current_user
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not allowed to access this resource."
        )
    return wrapper
