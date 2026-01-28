from typing import List, Optional

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from application.core.security import get_password_hash, verify_password
from application.crud.base import CRUDBase
from application.models.account import Account
from application.models.user import User
from application.schemas.user import UserCreate, UserUpdate

__all__ = ["CRUDUser", "user"]


class CRUDUser(CRUDBase[User, UserCreate, UserUpdate]):
    async def get_by_email(self, db: AsyncSession, *, email: str) -> Optional[User]:
        result = await db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()

    async def create(self, db: AsyncSession, *, obj_in: UserCreate) -> User:
        db_obj = User(
            email=obj_in.email,
            full_name=obj_in.full_name,
            password_hash=get_password_hash(obj_in.password),
        )
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def authenticate(self, db: AsyncSession, *, email: str, password: str) -> Optional[User]:
        user = await self.get_by_email(db, email=email)
        if not user:
            return None
        if not verify_password(password, user.password_hash):
            return None
        return user

    async def get_with_accounts_and_payments(self, db: AsyncSession, *, user_id: int) -> Optional[User]:
        result = await db.execute(
            select(User).options(selectinload(User.accounts), selectinload(User.payments)).where(User.id == user_id)
        )
        return result.scalar_one_or_none()

    async def get_users_with_balances(self, db: AsyncSession) -> List[dict]:
        result = await db.execute(
            select(
                User.id, User.email, User.full_name, func.coalesce(func.sum(Account.balance), 0).label("total_balance")
            )
            .outerjoin(Account)
            .group_by(User.id, User.email, User.full_name)
        )
        return [
            {"id": row.id, "email": row.email, "full_name": row.full_name, "total_balance": row.total_balance}
            for row in result.all()
        ]


user = CRUDUser(User)
