from pydantic import BaseModel, ConfigDict
from datetime import datetime


class SpeciesBase(BaseModel):
    scientific_name: str
    family: str
    common_name: str | None = None


class SpeciesCreate(SpeciesBase):
    pass


class Species(SpeciesBase):
    id: int
    created_at: datetime
    updated_at: datetime | None

    model_config = ConfigDict(from_attributes=True)