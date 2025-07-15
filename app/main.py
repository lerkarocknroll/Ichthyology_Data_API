from fastapi import FastAPI
from app.api.endpoints import species, samples, individuals

app = FastAPI(
    title="Ichthyology Data API",
    description="REST API для ихтиологической базы данных",
    version="1.0.0",
)

app.include_router(species.router)
app.include_router(samples.router)
app.include_router(individuals.router)


@app.get("/")
async def root():
    return {"message": "Ichthyology API. Go to /docs for documentation."}