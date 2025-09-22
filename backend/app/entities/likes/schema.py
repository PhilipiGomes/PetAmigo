from datetime import datetime

from pydantic import BaseModel, ConfigDict


class LikeOut(BaseModel):
    id: int
    user_id: int
    item_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
