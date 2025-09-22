from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from app.db import Base

class Photo(Base):
    __tablename__ = "photos"
    id = Column(Integer, primary_key=True, index=True)
    item_id = Column(Integer, ForeignKey('items.id', ondelete='CASCADE'), nullable=False)
    url = Column(String, nullable=False)
    is_cover = Column(Boolean, default=False)
