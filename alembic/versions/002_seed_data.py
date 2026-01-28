"""Seed initial data

Revision ID: 002
Revises: 001
Create Date: 2024-01-01 00:00:01.000000

"""
import sqlalchemy as sa
from alembic import op
from sqlalchemy.sql import column, table

revision = "002"
down_revision = "001"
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
        "accounts", column("id", sa.Integer), column("user_id", sa.Integer), column("balance", sa.Numeric)
    )

    # Pre-computed bcrypt hashes for "testpassword" and "adminpassword"
    op.bulk_insert(
        users_table,
        [
            {
                "id": 1,
                "email": "test@example.com",
                "full_name": "Test User",
                "password_hash": "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj3bp.gSInG2",  # testpassword
            }
        ],
    )

    op.bulk_insert(
        admins_table,
        [
            {
                "id": 1,
                "email": "admin@example.com",
                "full_name": "Test Admin",
                "password_hash": "$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW",  # adminpassword
            }
        ],
    )

    op.bulk_insert(accounts_table, [{"id": 1, "user_id": 1, "balance": 1000.00}])


def downgrade() -> None:
    op.execute("DELETE FROM accounts WHERE id = 1")
    op.execute("DELETE FROM users WHERE id = 1")
    op.execute("DELETE FROM admins WHERE id = 1")
