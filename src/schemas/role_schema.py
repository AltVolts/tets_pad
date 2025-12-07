from uuid import UUID
from pydantic import BaseModel, Field, ConfigDict


class RoleInDB(BaseModel):
    id: UUID
    name: str
    description: str

    model_config = ConfigDict(from_attributes=True)


class RoleCreate(BaseModel):
    name: str = Field(min_length=4, max_length=26)
    description: str = Field(max_length=256)


class RoleUpdate(BaseModel):
    name: str | None = Field(min_length=4, max_length=26)
    description: str | None = Field(max_length=256)
