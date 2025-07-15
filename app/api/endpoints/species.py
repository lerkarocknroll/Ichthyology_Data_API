from typing import List, Optional
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app import crud, schemas
from app.core.database import get_db

router = APIRouter(prefix="/species", tags=["species"])


@router.get("/", response_model=List[schemas.Species])
async def read_species(
    db: AsyncSession = Depends(get_db),
    family: Optional[str] = Query(None, description="Фильтр по семейству"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
):
    """
    Возвращает список видов с возможностью фильтрации по семейству.
    """
    if family:
        # простая фильтрация, можно расширить через CRUD
        from sqlalchemy import select
        from app.models.species import Species
        query = select(Species).where(Species.family == family).offset(skip).limit(limit)
        result = await db.execute(query)
        return result.scalars().all()
    else:
        return await crud.species.get_multi(db, skip=skip, limit=limit)