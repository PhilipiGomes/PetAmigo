from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from typing import Optional
from .service import toggle_like
from ...db import get_db
from ...auth import auth_service  # will correct below

router = APIRouter()

def get_current_user_id(authorization: Optional[str] = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail='Missing authorization')
    token = authorization.split()[-1]
    payload = auth_service.decode_token(token)
    return int(payload.get('sub'))

@router.post('/{item_id}/like')
def like_item(item_id: int, db: Session = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    return toggle_like(db, user_id, item_id)
