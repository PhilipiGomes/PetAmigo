import logging
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from .model import Like

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG)

def toggle_like(db: Session, user_id: int, item_id: int):
    logger.debug("toggle_like user=%s item=%s", user_id, item_id)
    existing = db.query(Like).filter(Like.user_id==user_id, Like.item_id==item_id).first()
    if existing:
        logger.debug("unliking")
        db.delete(existing)
        db.commit()
        return {"action": "unliked"}
    like = Like(user_id=user_id, item_id=item_id)
    db.add(like)
    try:
        db.commit()
    except IntegrityError as e:
        db.rollback()
        logger.exception("IntegrityError on like")
        return {"action": "error", "detail": str(e)}
    db.refresh(like)
    logger.debug("liked id=%s", like.id)
    return {"action": "liked", "id": like.id}
