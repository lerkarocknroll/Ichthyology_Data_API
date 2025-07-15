from typing import List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from datetime import date

from app import crud, schemas, models
from app.core.database import get_db

router = APIRouter(prefix="/samples", tags=["samples"])


@router.get("/", response_model=List[schemas.Sample])
async def read_samples(
    db: AsyncSession = Depends(get_db),
    region: Optional[str] = Query(None),
    date_from: Optional[date] = Query(None),
    date_to: Optional[date] = Query(None),
    species_id: Optional[int] = Query(None, description="ID вида, пробы содержащие этот вид"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
):
    """
    Возвращает список проб с фильтрацией.
    Если указан species_id, возвращаются только те пробы, в которых есть особи данного вида.
    """
    query = select(models.Sample)

    conditions = []
    if region:
        conditions.append(models.Sample.region == region)
    if date_from:
        conditions.append(models.Sample.date >= date_from)
    if date_to:
        conditions.append(models.Sample.date <= date_to)

    if species_id is not None:
        # подзапрос: пробы, содержащие особей с нужным видом
        subq = select(models.Individual.sample_id).where(models.Individual.species_id == species_id).distinct()
        conditions.append(models.Sample.id.in_(subq))

    if conditions:
        query = query.where(and_(*conditions))

    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    return result.scalars().all()