"""Create test users

Revision ID: 003
Revises: 002
Create Date: 2024-01-01 00:00:02.000000

"""
import sqlalchemy as sa
from alembic import op
from sqlalchemy.sql import column, table

revision = "003"
down_revision = "002"
branch_labels = None
depends_on = None


def upgrade() -> None:
    users_table = table(
        "users",
        column("id", sa.Integer),
        column("email", sa.String),
        column("full_name", sa.String),
        column("password_hash", sa.String),
    )

    admins_table = table(
        "admins",
        column("id", sa.Integer),
        column("email", sa.String),
        column("full_name", sa.String),
        column("password_hash", sa.String),
    )

    accounts_table = table(
        "accounts", 
        column("id", sa.Integer), 
        column("user_id", sa.Integer), 
        column("balance", sa.Numeric)
    )

    # Создаем тестового пользователя
    # Email: user@test.com, Password: password123
    op.bulk_insert(
        users_table,
        [
            {
                "id": 2,
                "email": "user@test.com",
                "full_name": "Test User",
                "password_hash": "$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW",  # password123
            }
        ],
    )

    # Создаем тестового администратора  
    # Email: admin@test.com, Password: admin123
    op.bulk_insert(
        admins_table,
        [
            {
                "id": 2,
                "email": "admin@test.com",
                "full_name": "Test Admin",
                "password_hash": "$2b$12$92IXUNpkjO0rOQ5byMi.Ye4oKoEa3Ro9llC/.og/at2.uheWG/igi",  # admin123
            }
        ],
    )

    # Создаем счет для тестового пользователя
    op.bulk_insert(
        accounts_table, 
        [
            {
                "id": 2, 
                "user_id": 2, 
                "balance": 500.00
            }
        ]
    )


def downgrade() -> None:
    op.execute("DELETE FROM accounts WHERE id = 2")
    op.execute("DELETE FROM users WHERE id = 2")
    op.execute("DELETE FROM admins WHERE id = 2")