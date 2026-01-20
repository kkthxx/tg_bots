from sqlalchemy import Column, String, BigInteger, UUID
import uuid
from .base import Base

class Bot(Base):
    __tablename__ = "bots"
    id = Column(UUID, primary_key=True, default=uuid.uuid4)
    token = Column(String, unique=True, nullable=False)
    owner_id = Column(BigInteger, nullable=False)
    name = Column(String)