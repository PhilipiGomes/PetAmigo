from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class ItemCreate(BaseModel):
    title: str
    description: Optional[str]
    type: str
    price: Optional[float]


class ItemOut(BaseModel):
    id: int
    title: str
    description: Optional[str]
    type: str
    price: Optional[float]
    created_at: Optional[datetime]

    model_config = ConfigDict(from_attributes=True)
