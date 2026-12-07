"""Énumérations de l'application.

Maintenu à la main : doit rester synchronisé avec data/enums.json,
qui est lu par le front et par l'outil d'export. Penser à modifier les deux.
"""

from enum import StrEnum


class Status(StrEnum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"


class Priority(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
