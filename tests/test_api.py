import pytest
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy import select

from app.main import app
from app.core.database import Base, get_db
from app.core.config import settings
from app.models import Species, Sample, Individual

# Тестовая БД (можно использовать отдельную)
TEST_DATABASE_URL = settings.DATABASE_URL + "_test"  # упрощённо

engine = create_async_engine(TEST_DATABASE_URL)
TestingSessionLocal = async_sessionmaker(engine, expire_on_commit=False)


async def override_get_db():
    async with TestingSessionLocal() as session:
        yield session

app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
async def setup_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    yield
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)


@pytest.mark.asyncio
async def test_create_individual():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # сначала создадим вид и пробу
        async with TestingSessionLocal() as db:
            species = Species(scientific_name="Salmo salar", family="Salmonidae")
            db.add(species)
            await db.commit()
            await db.refresh(species)

            sample = Sample(date="2023-06-15", region="White Sea")
            db.add(sample)
            await db.commit()
            await db.refresh(sample)

        # создаём особь
        payload = {
            "sample_id": sample.id,
            "species_id": species.id,
            "age": 4,
            "length": 65.5,
            "weight": 3200,
            "maturity_stage": "mature",
            "fecundity": 15000,
            "additional_data": {"parasites": "none"}
        }
        response = await ac.post("/individuals/", json=payload)
        assert response.status_code == 201
        data = response.json()
        assert data["species_id"] == species.id
        assert data["fecundity"] == 15000


@pytest.mark.asyncio
async def test_filter_individuals():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # заполним тестовыми данными
        async with TestingSessionLocal() as db:
            sp = Species(scientific_name="Gadus morhua", family="Gadidae")
            db.add(sp)
            await db.commit()
            await db.refresh(sp)

            sm = Sample(date="2023-07-20", region="Barents Sea")
            db.add(sm)
            await db.commit()
            await db.refresh(sm)

            ind1 = Individual(
                sample_id=sm.id,
                species_id=sp.id,
                length=70,
                weight=4500,
                fecundity=500000
            )
            ind2 = Individual(
                sample_id=sm.id,
                species_id=sp.id,
                length=55,
                weight=2100,
                fecundity=200000
            )
            db.add_all([ind1, ind2])
            await db.commit()

        response = await ac.get("/individuals/", params={"species_id": sp.id, "length_min": 60})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["length"] == 70