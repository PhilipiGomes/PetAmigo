from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from typing import Optional, List
from .service import add_comment, list_comments
from .schema import CommentCreate, CommentOut
from ...db import get_db
from ...auth import auth_service  # will correct below

router = APIRouter()

def get_current_user_id(authorization: Optional[str] = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail='Missing authorization')
    token = authorization.split()[-1]
    payload = auth_service.decode_token(token)
    return int(payload.get('sub'))

@router.post('/{item_id}/comments', response_model=CommentOut)
def add_comment_view(item_id: int, comment_in: CommentCreate, db: Session = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    try:
        return add_comment(db, user_id, item_id, comment_in.text)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get('/{item_id}/comments', response_model=List[CommentOut])
def list_comments_view(item_id: int, db: Session = Depends(get_db)):
    return list_comments(db, item_id)
