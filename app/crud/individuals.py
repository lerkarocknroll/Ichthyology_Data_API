from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_
from sqlalchemy.orm import selectinload

from app.crud.base import CRUDBase
from app.models.individuals import Individual
from app.models.samples import Sample
from app.schemas.individuals import IndividualCreate, IndividualUpdate, IndividualFilter


class CRUDIndividual(CRUDBase[Individual, IndividualCreate, IndividualUpdate]):
    async def get_multi_filtered(
        self, db: AsyncSession, filters: IndividualFilter
    ) -> List[Individual]:
        query = select(Individual).join(Sample, Individual.sample_id == Sample.id)

        conditions = []
        if filters.species_id is not None:
            conditions.append(Individual.species_id == filters.species_id)
        if filters.sample_id is not None:
            conditions.append(Individual.sample_id == filters.sample_id)
        if filters.maturity_stage is not None:
            conditions.append(Individual.maturity_stage == filters.maturity_stage)
        if filters.length_min is not None:
            conditions.append(Individual.length >= filters.length_min)
        if filters.length_max is not None:
            conditions.append(Individual.length <= filters.length_max)
        if filters.weight_min is not None:
            conditions.append(Individual.weight >= filters.weight_min)
        if filters.weight_max is not None:
            conditions.append(Individual.weight <= filters.weight_max)
        if filters.fecundity_min is not None:
            conditions.append(Individual.fecundity >= filters.fecundity_min)
        if filters.fecundity_max is not None:
            conditions.append(Individual.fecundity <= filters.fecundity_max)
        if filters.region is not None:
            conditions.append(Sample.region == filters.region)
        if filters.date_from is not None:
            conditions.append(Sample.date >= filters.date_from)
        if filters.date_to is not None:
            conditions.append(Sample.date <= filters.date_to)

        if conditions:
            query = query.where(and_(*conditions))

        query = query.offset(filters.offset).limit(filters.limit)
        result = await db.execute(query)
        return result.scalars().all()


individual = CRUDIndividual(Individual)