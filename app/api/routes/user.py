from typing import List
from app.deps.deps import get_user_service
from app.schemas.user import UserOut, UserUpdate
from app.core.permissions import admin_required, owner_or_admin_permission, user_or_admin_required
from app.service.user_service import UserService
from fastapi import Depends, APIRouter, status
from app.models import User

router = APIRouter()


@router.get("/me", response_model=UserOut)
async def me(service: UserService = Depends(get_user_service), current_user: dict = Depends(user_or_admin_required)):
    user = await service.get_user(current_user["id"])
    obj = UserOut.model_validate(user)
    return obj


@router.get("/users", response_model=List[UserOut])
async def list_view(service: UserService = Depends(get_user_service), _: dict = Depends(admin_required)):
    objects = await service.list_users()
    return objects


@router.get("/users/{id}", response_model=UserOut)
async def retrieve_view(id: int, service: UserService = Depends(get_user_service), _: dict = Depends(admin_required)):
    obj = await service.get_user(id)
    return obj


@router.patch("/users/{id}", response_model=UserOut)
async def update_view(id: int, obj_data: UserUpdate, service: UserService = Depends(get_user_service), _: dict = Depends(owner_or_admin_permission("id"))):
    obj_data = obj_data.model_dump(exclude_unset=True)
    obj = await service.update_user(id, obj_data)
    return obj


@router.delete("/users/{id}")
async def delete_view(id: int, service: UserService = Depends(get_user_service), _: dict = Depends(admin_required)):
    await service.delete_user(id)
    return {"detail": "User deleted successfully"}
