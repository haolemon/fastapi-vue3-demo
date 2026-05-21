from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.crud.base import BaseCRUD
from app.models.user import User


class UserCRUD(BaseCRUD[User]):
    def __init__(self):
        super().__init__(User)

    async def get_by_account(self, db: AsyncSession, account: str) -> User | None:
        result = await db.execute(
            select(User).where(User.account == account, User.delete_mark == False)
        )
        return result.scalar_one_or_none()


user_crud = UserCRUD()
