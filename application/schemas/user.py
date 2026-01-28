from decimal import Decimal
from typing import List, Optional

from pydantic import BaseModel, EmailStr

from .account import Account
from .payment import Payment


class UserBase(BaseModel):
    email: EmailStr
    full_name: str


class UserCreate(UserBase):
    password: str


class UserUpdate(UserBase):
    password: Optional[str] = None


class UserInDBBase(UserBase):
    id: int

    class Config:
        orm_mode = True


class User(UserInDBBase):
    pass


class UserInDB(UserInDBBase):
    password_hash: str


class UserWithAccountsAndPayments(UserInDBBase):
    accounts: List[Account] = []
    payments: List[Payment] = []


class UserWithBalance(UserInDBBase):
    total_balance: Decimal
