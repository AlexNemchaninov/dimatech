from typing import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from application.db.database import AsyncSessionLocal

__all__ = ["get_db"]


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
