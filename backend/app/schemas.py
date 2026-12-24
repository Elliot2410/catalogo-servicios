from enum import StrEnum
from pydantic import BaseModel, Field
from datetime import datetime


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
    
class ApplicationOut(ApplicationCreate):
    id: int
    created_at: datetime
