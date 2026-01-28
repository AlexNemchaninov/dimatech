from typing import List

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from application.crud.base import CRUDBase
from application.models.account import Account
from application.schemas.account import AccountCreate, AccountUpdate

__all__ = ["CRUDAccount", "account"]


class CRUDAccount(CRUDBase[Account, AccountCreate, AccountUpdate]):
    async def get_by_user_id(self, db: AsyncSession, *, user_id: int) -> List[Account]:
        result = await db.execute(select(Account).where(Account.user_id == user_id))
        return result.scalars().all()

    async def get_or_create_default(self, db: AsyncSession, *, user_id: int) -> Account:
        result = await db.execute(select(Account).where(Account.user_id == user_id))
        account = result.scalar_one_or_none()

        if not account:
            account = Account(user_id=user_id, balance=0)
            db.add(account)
            await db.commit()
            await db.refresh(account)

        return account


account = CRUDAccount(Account)
