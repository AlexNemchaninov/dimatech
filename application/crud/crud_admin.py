from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from application.core.security import get_password_hash, verify_password
from application.crud.base import CRUDBase
from application.models.user import Admin
from application.schemas.admin import AdminCreate, AdminUpdate

__all__ = ["CRUDAdmin", "admin"]


class CRUDAdmin(CRUDBase[Admin, AdminCreate, AdminUpdate]):
    async def get_by_email(self, db: AsyncSession, *, email: str) -> Optional[Admin]:
        result = await db.execute(select(Admin).where(Admin.email == email))
        return result.scalar_one_or_none()

    async def create(self, db: AsyncSession, *, obj_in: AdminCreate) -> Admin:
        db_obj = Admin(
            email=obj_in.email,
            full_name=obj_in.full_name,
            password_hash=get_password_hash(obj_in.password),
        )
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def authenticate(self, db: AsyncSession, *, email: str, password: str) -> Optional[Admin]:
        admin = await self.get_by_email(db, email=email)
        if not admin:
            return None
        if not verify_password(password, admin.password_hash):
            return None
        return admin


admin = CRUDAdmin(Admin)
