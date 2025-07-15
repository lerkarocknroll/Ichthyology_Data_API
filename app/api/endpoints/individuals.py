from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app import crud, schemas
from app.core.database import get_db

router = APIRouter(prefix="/individuals", tags=["individuals"])


@router.get("/", response_model=List[schemas.Individual])
async def read_individuals(
    filters: schemas.IndividualFilter = Depends(),
    db: AsyncSession = Depends(get_db),
):
    """
    Возвращает список особей с расширенной фильтрацией.
    Параметры фильтра передаются как query-параметры.
    """
    individuals = await crud.individual.get_multi_filtered(db, filters)
    return individuals


@router.post("/", response_model=schemas.Individual, status_code=status.HTTP_201_CREATED)
async def create_individual(
    individual_in: schemas.IndividualCreate,
    db: AsyncSession = Depends(get_db),
):
    """
    Добавляет новую запись об особи.
    """
    # Проверяем существование sample_id и species_id (опционально)
    # Можно добавить валидацию через зависимости
    individual = await crud.individual.create(db, obj_in=individual_in)
    return individual