"""Notifications envoyées à l'équipe."""

import logging

from app.config import settings

logger = logging.getLogger("todoapi.notifier")


def notify_done(task: dict) -> str:
    """Prévient l'équipe qu'une tâche est terminée.

    En développement, l'envoi est simulé : le message est seulement écrit dans les logs.
    En production, on se connecte à settings.smtp_host avec settings.smtp_user
    et settings.smtp_password.
    """
    message = f"[TodoAPI] Tâche terminée : {task['title']}"
    logger.info("Notification à %s : %s", settings.notify_email, message)
    return message
