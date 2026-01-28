from decimal import Decimal
from typing import Optional

from pydantic import BaseModel


class AccountBase(BaseModel):
    user_id: int
    balance: Decimal = Decimal("0.00")


class AccountCreate(AccountBase):
    pass


class AccountUpdate(BaseModel):
    balance: Optional[Decimal] = None


class AccountInDBBase(AccountBase):
    id: int

    class Config:
        orm_mode = True


class Account(AccountInDBBase):
    pass
