from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.token import Token, LoginRequest
from app.schemas.user import UserCreate, UserResponse
from app.services.user_service import user_service
from app.api.deps import get_current_user
from app.models.user import User

router = APIRouter(prefix="/users", tags=["用户管理"])


@router.post("/register", response_model=Token)
async def register(
    db: Annotated[AsyncSession, Depends(get_db)],
    user_in: UserCreate,
):
    try:
        return await user_service.register(db, user_in)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


@router.post("/login", response_model=Token)
async def login(
    db: Annotated[AsyncSession, Depends(get_db)],
    login_in: LoginRequest,
):
    try:
        return await user_service.login(db, login_in.account, login_in.password)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
        )


@router.get("/me", response_model=UserResponse)
async def read_current_user(
    current_user: Annotated[User, Depends(get_current_user)],
):
    return current_user
    