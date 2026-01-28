# Payment API

Асинхронное REST API приложение на FastAPI для обработки платежей.

## Возможности

- JWT авторизация для пользователей и администраторов
- CRUD операции для пользователей (только для админов)
- Получение данных пользователя, счетов и платежей
- Webhook для обработки платежей с проверкой SHA256 подписи
- Idempotent обработка платежей по transaction_id
- Автоматическое создание счетов при отсутствии

## Технологии

- Python 3.11
- FastAPI
- SQLAlchemy 2.0 (async)
- PostgreSQL
- Alembic
- JWT авторизация

## Установка и запуск

### С Docker Compose

```shell
cp .docker/back/.env.debug .docker/back/.env

docker compose -f .docker/compose.yml up -d
docker compose -f .docker/compose.yml exec back bash -c "alembic upgrade head"
```

### Локально

```shell
pip install poetry 
poetry install

cp .docker/back/.env.debug .env
# TODO: Изменить параметры БД

alembic upgrade head

uvicorn application.main:app --host 0.0.0.0 --port 8000
```

# Документация API
После запуска приложения документация доступна по адресу:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
