"""Route de statistiques."""

import sqlite3

from fastapi import APIRouter, Depends

from app.db import all_tasks, get_conn
from app.services.report import build_report

router = APIRouter(tags=["stats"])


@router.get("/stats")
def get_stats(conn: sqlite3.Connection = Depends(get_conn)):
    """Statistiques globales : volumes par statut, taux de complétion, retards."""
    return build_report(all_tasks(conn))
