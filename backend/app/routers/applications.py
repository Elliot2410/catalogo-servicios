from fastapi import APIRouter, HTTPException, status, Depends
from ..schemas import ApplicationCreate, ApplicationOut, ApplicationUpdate, Role
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Application
from ..dependencies import get_current_user, require_role

router = APIRouter(prefix="/applications", tags=["Applications"], dependencies=[Depends(get_current_user)])


@router.post("", status_code=status.HTTP_201_CREATED, response_model=ApplicationOut, dependencies=[Depends(require_role(Role.ADMIN,Role.ARCHITECT))],)
def create_application(application: ApplicationCreate, db: Session = Depends(get_db)):
    new_application = Application(**application.model_dump())
    db.add(new_application)
    try: 
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail= "Ya existe una aplicación con ese nombre",)
    db.refresh(new_application)
    return new_application

@router.get("/{id}", response_model=ApplicationOut)
def get_application(id: int, db:Session = Depends(get_db)):
    application = db.get(Application, id)
    if application is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No se encontró la aplicación {id} que solicitaste",)
    return application

@router.get("", response_model=list[ApplicationOut])
def list_applications(db: Session = Depends(get_db)):
    return db.scalars(select(Application).order_by(Application.id)).all()


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_role(Role.ADMIN))],)
def delete_application(id: int, db: Session = Depends(get_db)):
    application = db.get(Application, id)
    if application is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No se encontró la aplicación {id} que solicitaste",)
    db.delete(application)
    db.commit()

@router.patch("/{id}", response_model=ApplicationOut, dependencies=[Depends(require_role(Role.ADMIN, Role.ARCHITECT))],)
def update_application(id: int, changes: ApplicationUpdate, db: Session = Depends(get_db)):
    application = db.get(Application, id)
    if application is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No se encontró la aplicación que solicitaste")
    for field, value in changes.model_dump(exclude_unset=True).items():
        setattr(application, field, value)
    try:
        db.commit()
    except IntegrityError: 
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail= f"Ya existe una aplicación con ese nombre",)
    db.refresh(application)
    return application