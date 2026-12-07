"""Point d'entrée de l'API TodoAPI."""

from fastapi import FastAPI

from app.routers import stats, tags, tasks

app = FastAPI(
    title="TodoAPI",
    version="0.1.0",
    description="API de gestion de tâches — Starter Kit CODA, module PTP.",
)

app.include_router(tasks.router)
app.include_router(tags.router)
app.include_router(stats.router)


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}
