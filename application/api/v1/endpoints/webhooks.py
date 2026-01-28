from typing import Any

from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.ext.asyncio import AsyncSession

from application import crud
from application.core.security import verify_webhook_signature
from application.db.deps import get_db
from application.schemas.payment import Payment, PaymentWebhook

__all__ = ["router"]

router = APIRouter()


@router.post("/payment", response_model=Payment)
async def process_payment_webhook(
    *,
    request: Request,
    db: AsyncSession = Depends(get_db),
    payment_data: PaymentWebhook,
) -> Any:
    # Получаем тело запроса для проверки подписи
    body = await request.body()
    signature = request.headers.get("X-Signature")

    if not signature or not verify_webhook_signature(body, signature):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid webhook signature")

    # Проверяем idempotency по transaction_id
    existing_payment = await crud.payment.get_by_transaction_id(db, transaction_id=payment_data.transaction_id)
    if existing_payment:
        return existing_payment

    # Проверяем существование пользователя
    user = await crud.user.get(db, id=payment_data.user_id)
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    # Получаем или создаем счет пользователя
    account = await crud.account.get_or_create_default(db, user_id=payment_data.user_id)

    # Используем транзакцию для атомарного обновления баланса и создания платежа
    async with db.begin():
        # Обновляем баланс счета
        account.balance += payment_data.amount
        db.add(account)

        # Создаем запись о платеже
        payment = await crud.payment.create(
            db,
            obj_in={
                "transaction_id": payment_data.transaction_id,
                "user_id": payment_data.user_id,
                "account_id": account.id,
                "amount": payment_data.amount,
            },
        )

    return payment
