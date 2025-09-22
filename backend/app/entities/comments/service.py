import logging
from sqlalchemy.orm import Session
from .model import Comment

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG)

def add_comment(db: Session, user_id: int, item_id: int, text: str):
    logger.debug("add_comment user=%s item=%s text_len=%s", user_id, item_id, len(text))
    if len(text.strip()) < 3:
        logger.debug("comment too short")
        raise ValueError("Comment too short")
    c = Comment(user_id=user_id, item_id=item_id, text=text.strip())
    db.add(c)
    db.commit()
    db.refresh(c)
    return c

def list_comments(db: Session, item_id: int):
    return db.query(Comment).filter(Comment.item_id==item_id).order_by(Comment.created_at.desc()).all()
