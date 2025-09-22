from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .schema import ItemCreate, ItemOut
from .service import create_item, list_items, get_item
from ...db import get_db

router = APIRouter()

@router.post('/', response_model=ItemOut)
def create_item_view(item_in: ItemCreate, db: Session = Depends(get_db)):
    return create_item(db, item_in)

@router.get('/', response_model=List[ItemOut])
def list_items_view(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    return list_items(db, skip, limit)

@router.get('/{item_id}', response_model=ItemOut)
def get_item_view(item_id: int, db: Session = Depends(get_db)):
    item = get_item(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail='Item not found')
    return item
