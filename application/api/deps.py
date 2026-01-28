from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt
from sqlalchemy.ext.asyncio import AsyncSession

from application import crud
from application.core.config import settings
from application.db.deps import get_db
from application.models.user import Admin, User
from application.schemas.token import TokenPayload

__all__ = ["security_scheme", "get_current_user", "get_current_admin"]

security_scheme = HTTPBearer()


async def get_current_user(
    db: AsyncSession = Depends(get_db), credentials: HTTPAuthorizationCredentials = Depends(security_scheme)
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(credentials.credentials, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        token_data = TokenPayload(**payload)
    except JWTError:
        raise credentials_exception

    if token_data.role != "user":
        raise credentials_exception

    user = await crud.user.get(db, id=token_data.sub)
    if user is None:
        raise credentials_exception
    return user


async def get_current_admin(
    db: AsyncSession = Depends(get_db), credentials: HTTPAuthorizationCredentials = Depends(security_scheme)
) -> Admin:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(credentials.credentials, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        token_data = TokenPayload(**payload)
    except JWTError:
        raise credentials_exception

    if token_data.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not enough permissions")

    admin = await crud.admin.get(db, id=token_data.sub)
    if admin is None:
        raise credentials_exception
    return admin
