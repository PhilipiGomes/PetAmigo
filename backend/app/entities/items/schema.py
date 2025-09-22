from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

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
