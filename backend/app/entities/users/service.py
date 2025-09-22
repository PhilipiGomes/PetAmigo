import logging
from sqlalchemy.orm import Session
from passlib.hash import bcrypt
from .model import User
from ...db import SessionLocal

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.DEBUG)

def create_user(db: Session, user_in):
    logger.debug("create_user called with %s", getattr(user_in, 'dict', lambda: str(user_in))())
    existing = db.query(User).filter(User.email == user_in.email).first()
    if existing:
        logger.debug("email already registered: %s", user_in.email)
        raise ValueError("Email already registered")
    hashed = bcrypt.hash(user_in.password)
    user = User(name=user_in.name, email=user_in.email, phone=user_in.phone, password_hash=hashed)
    db.add(user)
    db.commit()
    db.refresh(user)
    logger.debug("user created id=%s", user.id)
    return user

def authenticate(db: Session, email: str, password: str):
    logger.debug("authenticate: %s", email)
    user = db.query(User).filter(User.email == email).first()
    if not user:
        logger.debug("user not found")
        return None
    if not bcrypt.verify(password, user.password_hash):
        logger.debug("invalid password")
        return None
    return user
