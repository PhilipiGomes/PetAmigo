from datetime import datetime, timedelta
from typing import Optional

import jwt

from ..config import settings

ALGO = "HS256"


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            minutes=settings.access_token_expire_minutes
        )
    to_encode.update({"exp": expire})
    encoded = jwt.encode(to_encode, settings.secret_key, algorithm=ALGO)
    return encoded


def decode_token(token: str):
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[ALGO])
        return payload
    except jwt.ExpiredSignatureError:
        raise
    except Exception:
        raise
