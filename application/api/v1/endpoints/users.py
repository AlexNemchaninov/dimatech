from typing import Any, List

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from application import crud
from application.api import deps
from application.db.deps import get_db
from application.models.user import User
from application.schemas.account import Account
from application.schemas.payment import Payment
from application.schemas.user import User as UserSchema

__all__ = ["router"]

router = APIRouter()


@router.get("/me", response_model=UserSchema)
async def read_user_me(
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    return current_user


@router.get("/me/accounts", response_model=List[Account])
async def read_user_accounts(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    accounts = await crud.account.get_by_user_id(db, user_id=current_user.id)
    return accounts


@router.get("/me/payments", response_model=List[Payment])
async def read_user_payments(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(deps.get_current_user),
) -> Any:
    payments = await crud.payment.get_by_user_id(db, user_id=current_user.id)
    return payments
