# TodoAPI — Starter Kit

API de gestion de tâches en Python / FastAPI, utilisée comme fil rouge de la journée « Trucs et astuces de productivité » (CODA Orléans, Bachelor Informatique B2).

Les consignes des missions sont dans [MISSIONS.md](MISSIONS.md) (dans VS Code : Ctrl+Shift+V pour l'aperçu).
Les raccourcis clavier utiles sont rassemblés dans [RACCOURCIS.md](RACCOURCIS.md).

## Installation

### Méthode conseillée : uv

[uv](https://docs.astral.sh/uv/) crée l'environnement et installe les dépendances en quelques secondes. Il sert aussi pendant les missions pour installer Graphify.

1. Installer uv (une seule fois) :

   ```bash
   # macOS / Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   # Windows (PowerShell)
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

2. Dans le dossier du projet :

   ```bash
   uv venv --python 3.12                    # installe Python 3.12 si besoin, crée .venv
   uv pip install -r requirements-dev.txt
   source .venv/bin/activate                # Windows : .venv\Scripts\activate
   pytest -q                                # 24 tests verts : vous êtes prêts
   ```

### Sans uv

Python 3.11 ou plus récent est nécessaire.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements-dev.txt
pytest -q
```

Les deux méthodes installent exactement les mêmes dépendances (`requirements-dev.txt`).

## Démarrer le projet (procédure actuelle)

Avant chaque démo ou chaque session de test, il faut réinitialiser l'environnement de développement à la main. Cela prend 6 étapes, dans cet ordre :

1. Supprimer l'ancienne base : `rm -f todo.db` (Windows PowerShell : `Remove-Item todo.db -ErrorAction Ignore`)
2. Recréer les tables : `python -c "from app.db import init_db; init_db()"`
3. Charger les données de démonstration : `python -m app.seed`
4. Vérifier le style du code : `ruff check .`
5. Lancer les tests : `pytest -q`
6. Démarrer le serveur : `uvicorn app.main:app --reload`

L'API est alors disponible sur http://127.0.0.1:8000 et sa documentation interactive sur http://127.0.0.1:8000/docs.

## API

| Méthode | Route | Rôle |
| --- | --- | --- |
| GET | `/tasks` | Liste paginée (`page`, `size`), recherche dans le titre (`q`), filtre par statut (`status`) |
| GET | `/tasks/{id}` | Détail d'une tâche |
| POST | `/tasks` | Création (`title`, `description`, `priority`, `due_date`, `tags`) |
| PATCH | `/tasks/{id}` | Modification partielle |
| DELETE | `/tasks/{id}` | Suppression |
| GET, POST, PATCH, DELETE | `/tags`, `/tags/{id}` | Gestion des tags |
| GET | `/stats` | Statistiques : volumes par statut, taux de complétion, tâches en retard |

Les dates d'échéance (`due_date`) sont renvoyées au format `AAAA-MM-JJ`.

## Organisation du code

```
app/
  main.py            application FastAPI et routes
  config.py          configuration (variables d'environnement)
  db.py              accès SQLite
  enums.py           statuts et priorités
  schemas.py         schémas Pydantic
  utils.py           fonctions utilitaires (pagination, texte, dates)
  seed.py            données de démonstration
  routers/           routes : tasks, tags, stats
  services/          rapport de statistiques, notifications
data/enums.json      statuts et priorités, lus par le front
tests/               tests pytest
```

## Dette connue

- `app/enums.py` est maintenu à la main en double de `data/enums.json`. Chaque ajout de statut ou de priorité doit être fait aux deux endroits.
- Il faut ajouter une entité `projects` (nom, description, couleur) avec ses routes CRUD. Elle aura exactement la même structure que `tags` : schémas dans `schemas.py`, routeur dans `routers/`, tests dans `tests/`.
- La fonction `calc` de `app/services/report.py` est difficile à lire et à faire évoluer.
