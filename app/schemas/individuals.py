from pydantic import BaseModel, ConfigDict, Field
from datetime import datetime
from typing import Any, Optional


class IndividualBase(BaseModel):
    sample_id: int
    species_id: int
    age: Optional[int] = None
    length: Optional[float] = None
    weight: Optional[float] = None
    maturity_stage: Optional[str] = None
    fecundity: Optional[int] = None
    additional_data: Optional[dict[str, Any]] = None


class IndividualCreate(IndividualBase):
    pass


class Individual(IndividualBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime]

    model_config = ConfigDict(from_attributes=True)


# Параметры фильтрации для GET /individuals
class IndividualFilter(BaseModel):
    species_id: Optional[int] = None
    sample_id: Optional[int] = None
    maturity_stage: Optional[str] = None
    length_min: Optional[float] = Field(None, ge=0)
    length_max: Optional[float] = Field(None, ge=0)
    weight_min: Optional[float] = Field(None, ge=0)
    weight_max: Optional[float] = Field(None, ge=0)
    fecundity_min: Optional[int] = Field(None, ge=0)
    fecundity_max: Optional[int] = Field(None, ge=0)
    region: Optional[str] = None
    date_from: Optional[date] = None
    date_to: Optional[date] = None
    limit: int = Field(100, ge=1, le=1000)
    offset: int = Field(0, ge=0)