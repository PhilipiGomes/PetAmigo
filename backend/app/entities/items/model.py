from sqlalchemy import Column, Integer, String, Text, Numeric, DateTime
from sqlalchemy.sql import func
from ...db import Base

class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False, index=True)
    description = Column(Text)
    type = Column(String(20), nullable=False)
    price = Column(Numeric(10,2))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
