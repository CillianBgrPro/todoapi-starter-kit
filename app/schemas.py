"""Schémas Pydantic des entrées et sorties de l'API."""

from pydantic import BaseModel, Field

from app.enums import Priority, Status


class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str | None = None
    priority: Priority = Priority.MEDIUM
    # Chaîne libre pour accepter les dates saisies dans le front
    due_date: str | None = None
    tags: list[str] = []


class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    status: Status | None = None
    priority: Priority | None = None
    due_date: str | None = None


class Task(BaseModel):
    id: int
    title: str
    description: str | None
    status: Status
    priority: Priority
    due_date: str | None
    created_at: str
    tags: list[str]


class TaskPage(BaseModel):
    items: list[Task]
    page: int
    size: int
    total: int
    pages: int


class TagCreate(BaseModel):
    name: str = Field(min_length=1, max_length=50)
    color: str = "#888888"


class TagUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=50)
    color: str | None = None


class Tag(BaseModel):
    id: int
    name: str
    color: str
