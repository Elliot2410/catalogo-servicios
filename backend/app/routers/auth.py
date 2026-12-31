from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User
from ..schemas import Token
from ..security import DUMMY_HASH, create_access_token, verify_password

router = APIRouter(tags=["Auth"])

@router.post("/login", response_model=Token)
def login(
    credentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db),
):
    user = db.scalar(select(User).where(User.email == credentials.username.lower()))
    hashed_password = user.hashed_password if user else DUMMY_HASH
    password_ok = verify_password(credentials.password, hashed_password)

    if user is None or not password_ok:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Correo o contraseña incorrectos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return Token(access_token=create_access_token(user.id))
