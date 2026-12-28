from datetime import UTC, datetime
from fastapi import APIRouter, HTTPException, status
from ..schemas import ApplicationCreate, ApplicationOut, ApplicationUpdate

router = APIRouter(prefix="/applications", tags=["Applications"])

applications: dict[int, ApplicationOut] = {}
next_id = 1

@router.post("", status_code=status.HTTP_201_CREATED, response_model=ApplicationOut)
def create_application(application: ApplicationCreate):
    global next_id
    #¿El nombre ya existe?
    for existing in applications.values():
        if existing.name == application.name:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"Ya existe una aplicación llamada {application.name}",) 

    new_application = ApplicationOut(id = next_id, created_at=datetime.now(UTC), **application.model_dump(),)
    applications[next_id] = new_application
    next_id += 1
    return new_application

@router.get("/{id}", response_model=ApplicationOut)
def get_application(id: int):
    application = applications.get(id)
    if application is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No se encontró la aplicación {id} que solicitaste",)
    return application

@router.get("", response_model=list[ApplicationOut])
def list_applications():
    return list(applications.values())


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_application(id: int):
    if id not in applications:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No se encontró la aplicación {id} que solicitaste",)
    del applications[id]

@router.patch("/{id}", response_model=ApplicationOut)
def update_application(id: int, changes: ApplicationUpdate):
    application = applications.get(id)
    if application is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No se encontró la aplicación que solicitaste")
    for existing in applications.values():
        if existing.id != id and existing.name == changes.name:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"Ya existe una aplicación con ese nombre")
    updated = application.model_copy(update=changes.model_dump(exclude_unset=True))
    applications[id] = updated
    return updated