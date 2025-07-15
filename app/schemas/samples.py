from pydantic import BaseModel, ConfigDict
from datetime import date, datetime
from typing import Any


class SampleBase(BaseModel):
    date: date
    region: str
    latitude: float | None = None
    longitude: float | None = None
    water_temperature: float | None = None
    collection_method: str | None = None
    additional_data: dict[str, Any] | None = None


class SampleCreate(SampleBase):
    pass


class Sample(SampleBase):
    id: int
    created_at: datetime
    updated_at: datetime | None

    model_config = ConfigDict(from_attributes=True)