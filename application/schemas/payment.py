from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel


class PaymentBase(BaseModel):
    transaction_id: str
    user_id: int
    account_id: int
    amount: Decimal


class PaymentCreate(PaymentBase):
    pass


class PaymentInDBBase(PaymentBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True


class Payment(PaymentInDBBase):
    pass


class PaymentWebhook(BaseModel):
    transaction_id: str
    user_id: int
    amount: Decimal
