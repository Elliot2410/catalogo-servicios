from fastapi import APIRouter, HTTPException, status, Depends
from ..schemas import UserOut, UserCreate   
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User
from ..security import hash_password
from ..dependencies import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("", status_code=status.HTTP_201_CREATED, response_model= UserOut)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(email=user.email.lower(), hashed_password = hash_password(user.password),)
    db.add(new_user)
    try: 
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail= "Ya existe ese usuario",)
    db.refresh(new_user)
    return new_user

@router.get("/me", response_model= UserOut)
def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user 


