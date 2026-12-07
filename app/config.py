"""Configuration de l'application, lue depuis les variables d'environnement."""

import os
from dataclasses import dataclass


@dataclass
class Settings:
    db_path: str = os.getenv("TODO_DB_PATH", "todo.db")
    notify_email: str = os.getenv("NOTIFY_EMAIL", "equipe@example.com")
    smtp_host: str = os.getenv("NOTIFY_SMTP_HOST", "smtp.example.com")
    smtp_user: str = os.getenv("NOTIFY_SMTP_USER", "todoapi")
    # TODO: retirer la valeur par défaut avant la mise en production
    smtp_password: str = os.getenv("NOTIFY_SMTP_PASSWORD", "Coda-Smtp-2026!")


settings = Settings()
