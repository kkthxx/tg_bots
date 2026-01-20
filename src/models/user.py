from sqlalchemy import Column, String, BigInteger, Integer, Boolean, ForeignKey, UUID
from .base import Base


class User(Base):
    __tablename__ = "bot_users"
    # Composite Primary Key for Partitioning
    bot_id = Column(UUID, ForeignKey("bots.id"), primary_key=True)
    telegram_id = Column(BigInteger, primary_key=True)

    username = Column(String)
    credits = Column(Integer, default=5)
    is_premium = Column(Boolean, default=False)