"""Charge des données de démonstration : python -m app.seed"""

import random
from datetime import date, timedelta

from app.db import connect
from app.utils import now_iso

TITLES = [
    "Réunion client vendredi",
    "Préparer la démo du sprint",
    "Corriger le bug de connexion",
    "Écrire les tests de l'API",
    "Réviser le partiel de réseau",
    "Acheter des câbles HDMI",
    "Mettre à jour le README",
    "Répondre au mail de l'école",
    "Déployer la version 1.2",
    "Faire les courses",
    "Relire la PR de Sofiane",
    "Planifier la rétrospective",
    "Configurer la CI",
    "Nettoyer le dépôt Git",
    "Rédiger le rapport de stage",
    "Réserver la salle de réunion",
    "Envoyer le devis au client",
    "Mettre à jour les dépendances",
    "Préparer l'entretien d'alternance",
    "Sauvegarder la base de données",
]

TAGS = [
    ("urgent", "#e5484d"),
    ("cours", "#3e63dd"),
    ("projet", "#30a46c"),
    ("perso", "#f76b15"),
    ("admin", "#8e8c99"),
]


def seed(path: str | None = None, count: int = 50) -> None:
    rng = random.Random(42)
    conn = connect(path)
    tag_ids = []
    for name, color in TAGS:
        cursor = conn.execute("INSERT INTO tags (name, color) VALUES (?, ?)", (name, color))
        tag_ids.append(cursor.lastrowid)

    today = date.today()
    for i in range(count):
        title = TITLES[i % len(TITLES)]
        if i >= len(TITLES):
            title = f"{title} ({i // len(TITLES) + 1})"
        status = rng.choices(["todo", "in_progress", "done"], weights=[4, 2, 4])[0]
        priority = rng.choice(["low", "medium", "high"])
        due = today + timedelta(days=rng.randint(-10, 30))
        due_date = due.isoformat() if rng.random() < 0.7 else None
        deleted = 1 if i % 9 == 4 else 0
        cursor = conn.execute(
            "INSERT INTO tasks (title, status, priority, due_date, created_at, deleted) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (title, status, priority, due_date, now_iso(), deleted),
        )
        for tag_id in rng.sample(tag_ids, rng.randint(0, 2)):
            conn.execute(
                "INSERT INTO task_tags (task_id, tag_id) VALUES (?, ?)",
                (cursor.lastrowid, tag_id),
            )
    conn.commit()
    conn.close()


if __name__ == "__main__":
    seed()
    print("Données de démonstration chargées.")
