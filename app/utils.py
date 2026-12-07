"""Fonctions utilitaires partagées."""

import unicodedata
from datetime import datetime


def normalize_text(value: str) -> str:
    """Met en minuscules et retire les accents : "Réunion" devient "reunion"."""
    decomposed = unicodedata.normalize("NFKD", value)
    return "".join(c for c in decomposed if not unicodedata.combining(c)).lower()


def paginate(items: list, page: int = 1, size: int = 20) -> dict:
    """Découpe une liste en pages. La première page est la page 1."""
    if page < 1 or size < 1:
        raise ValueError("page et size doivent être supérieurs ou égaux à 1")
    start = (page - 1) * size
    return {
        "items": items[start : start + size],
        "page": page,
        "size": size,
        "total": len(items),
        "pages": max(1, -(-len(items) // size)),
    }


def parse_due_date(value: str | None) -> str | None:
    """Convertit une date d'échéance saisie en date ISO (AAAA-MM-JJ)."""
    if not value:
        return None
    try:
        return datetime.strptime(value, "%d/%m/%Y").date().isoformat()
    except ValueError:
        return None


def now_iso() -> str:
    return datetime.now().replace(microsecond=0).isoformat()
