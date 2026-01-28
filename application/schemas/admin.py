from typing import Optional

from pydantic import BaseModel, EmailStr


class AdminBase(BaseModel):
    email: EmailStr
    full_name: str


class AdminCreate(AdminBase):
    password: str


class AdminUpdate(AdminBase):
    password: Optional[str] = None


class AdminInDBBase(AdminBase):
    id: int

    class Config:
        orm_mode = True


class Admin(AdminInDBBase):
    pass


class AdminInDB(AdminInDBBase):
    password_hash: str
