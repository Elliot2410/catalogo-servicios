from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, Field, field_validator, ConfigDict


class Criticality(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class ApplicationType(StrEnum):
    APPLICATION = "application"
    COMPONENT = "component"
    EXTERNAL = "external"

class Lifecycle(StrEnum):
    PLANNED = "planned"
    ACTIVE = "active"
    RETIRED = "retired"

class ApplicationCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    type: ApplicationType
    criticality: Criticality
    description: str | None = Field(default = None, max_length=500)
    lifecycle: Lifecycle = Lifecycle.ACTIVE

class ApplicationUpdate(BaseModel):
    name: str | None = Field(default= None, min_length=1, max_length=100)
    type: ApplicationType | None = None
    criticality: Criticality | None = None
    description: str | None = Field(default = None, max_length=500)
    lifecycle: Lifecycle | None = None

    @field_validator("name", "type", "criticality", "lifecycle")
    @classmethod
    def reject_null(cls, value):
        if value is None:
            raise ValueError("Este campo no puede ser null")
        return value

class ApplicationOut(ApplicationCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
