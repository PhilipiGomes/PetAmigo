from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from datetime import timedelta
from .schema import UserCreate, UserOut, Token
from .service import create_user, authenticate
from ...db import get_db
from ...auth.auth_service import create_access_token
from pydantic import ValidationError

router = APIRouter()

@router.post('/register', response_model=UserOut)
def register(user_in: dict = Body(...), db: Session = Depends(get_db)):
    # Accept flexible JSON body and validate inside route to provide clearer errors.
    try:
        # Support both pydantic v1 and v2 model construction
        try:
            user_obj = UserCreate(**user_in)
        except TypeError:
            # fallback if signature differs
            user_obj = UserCreate.parse_obj(user_in)
    except Exception as e:
        # Return a 400 with validation details (helps tests diagnose failures)
        raise HTTPException(status_code=400, detail=f'Invalid payload: {e}')
    try:
        user = create_user(db, user_obj)
        return user
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post('/login', response_model=Token)
def login(form_data: dict = Body(...), db: Session = Depends(get_db)):
    # Accept JSON with email and password
    email = form_data.get('email') or form_data.get('username') or form_data.get('user')
    password = form_data.get('password')
    if not email or not password:
        raise HTTPException(status_code=400, detail='email and password required')
    user = authenticate(db, email, password)
    if not user:
        raise HTTPException(status_code=401, detail='Invalid credentials')
    token = create_access_token({'sub': str(user.id)})
    return {'access_token': token, 'token_type': 'bearer'}
