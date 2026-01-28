from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from application.crud.base import CRUDBase
from application.models.payment import Payment
from application.schemas.payment import PaymentBase, PaymentCreate

__all__ = ["CRUDPayment", "payment"]


class CRUDPayment(CRUDBase[Payment, PaymentCreate, PaymentBase]):
    async def get_by_transaction_id(self, db: AsyncSession, *, transaction_id: str) -> Optional[Payment]:
        result = await db.execute(select(Payment).where(Payment.transaction_id == transaction_id))
        return result.scalar_one_or_none()

    async def get_by_user_id(self, db: AsyncSession, *, user_id: int) -> List[Payment]:
        result = await db.execute(select(Payment).where(Payment.user_id == user_id))
        return result.scalars().all()


payment = CRUDPayment(Payment)
