from fastapi import APIRouter, HTTPException, status, Depends
from ..schemas import UserOut, UserCreate, Role, RoleUpdate 
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User
from ..security import hash_password
from ..dependencies import get_current_user, require_role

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

@router.patch("/{id}/role", response_model=UserOut)
def update_user_role(
    id: int,
    changes: RoleUpdate, db: Session = Depends(get_db), current_user: User = Depends(require_role(Role.ADMIN))
):
    if id == current_user.id:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="No puedes cambiar tu propio rol",)
    user = db.get(User, id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No se encontro el usuario")
    user.role = changes.role
    db.commit()
    db.refresh(user)
    return user
