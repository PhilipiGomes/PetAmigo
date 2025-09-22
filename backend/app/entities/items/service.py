import logging
from sqlalchemy.orm import Session
from .model import Item

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG)

def create_item(db: Session, item_in):
    logger.debug("create_item %s", getattr(item_in,'dict',lambda: str(item_in))())
    item = Item(title=item_in.title, description=item_in.description or "", type=item_in.type, price=item_in.price)
    db.add(item)
    db.commit()
    db.refresh(item)
    logger.debug("item created id=%s", item.id)
    return item

def list_items(db: Session, skip: int = 0, limit: int = 50):
    logger.debug("list_items skip=%s limit=%s", skip, limit)
    return db.query(Item).offset(skip).limit(limit).all()

def get_item(db: Session, item_id: int):
    return db.query(Item).filter(Item.id == item_id).first()
