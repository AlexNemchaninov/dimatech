from sqlalchemy import Column, ForeignKey, Integer, Numeric
from sqlalchemy.orm import relationship

from application.db.database import Base

__all__ = ["Account"]


class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    balance = Column(Numeric(precision=10, scale=2), default=0, nullable=False)

    user = relationship("User", back_populates="accounts")
    payments = relationship("Payment", back_populates="account")
