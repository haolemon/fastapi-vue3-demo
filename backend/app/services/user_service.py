from uuid import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from app.crud.user_crud import user_crud
from app.schemas.token import Token
from app.schemas.user import UserCreate
from app.core.security import get_password_hash, verify_password, create_access_token
from app.models.user import User


class UserService:
    async def register(self, db: AsyncSession, user_in: UserCreate) -> Token:
        existing = await user_crud.get_by_account(db, user_in.account)
        if existing:
            raise ValueError("账号已存在")
        user_data = user_in.model_dump()
        user_data["password"] = get_password_hash(user_data["password"])
        user = await user_crud.create(db, user_data)
        token = create_access_token({"sub": str(user.id)})
        return Token(access_token=token)

    async def login(self, db: AsyncSession, account: str, password: str) -> Token:
        user = await user_crud.get_by_account(db, account)
        if not user or not verify_password(password, user.password):
            raise ValueError("账号或密码错误")
        token = create_access_token({"sub": str(user.id)})
        return Token(access_token=token)

    async def get_current_user(self, db: AsyncSession, user_id: str) -> User:
        user = await user_crud.get(db, UUID(user_id))
        if not user:
            raise ValueError("用户不存在")
        return user


user_service = UserService()
