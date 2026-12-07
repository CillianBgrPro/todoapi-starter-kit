"""Routes de gestion des tâches."""

import sqlite3

from fastapi import APIRouter, Depends, HTTPException, Query

from app.db import get_conn
from app.enums import Status
from app.schemas import Task, TaskCreate, TaskPage, TaskUpdate
from app.services.notifier import notify_done
from app.utils import normalize_text, now_iso, paginate, parse_due_date

router = APIRouter(prefix="/tasks", tags=["tasks"])


def build_task(conn: sqlite3.Connection, row: sqlite3.Row, tags=[]) -> dict:
    """Construit la représentation API d'une tâche, avec ses tags."""
    for tag_row in conn.execute(
        "SELECT tags.name FROM tags "
        "JOIN task_tags ON task_tags.tag_id = tags.id "
        "WHERE task_tags.task_id = ? ORDER BY tags.name",
        (row["id"],),
    ):
        tags.append(tag_row["name"])
    return {
        "id": row["id"],
        "title": row["title"],
        "description": row["description"],
        "status": row["status"],
        "priority": row["priority"],
        "due_date": row["due_date"],
        "created_at": row["created_at"],
        "tags": tags,
    }


def get_task_row(conn: sqlite3.Connection, task_id: int) -> sqlite3.Row:
    row = conn.execute("SELECT * FROM tasks WHERE id = ? AND deleted = 0", (task_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Tâche introuvable")
    return row


def get_or_create_tag(conn: sqlite3.Connection, name: str) -> int:
    row = conn.execute("SELECT id FROM tags WHERE name = ?", (name,)).fetchone()
    if row is not None:
        return row["id"]
    return conn.execute("INSERT INTO tags (name) VALUES (?)", (name,)).lastrowid


@router.get("", response_model=TaskPage)
def list_tasks(
    q: str | None = None,
    status: Status | None = None,
    page: int = Query(1, ge=1),
    size: int = Query(20, ge=1, le=100),
    conn: sqlite3.Connection = Depends(get_conn),
):
    """Liste les tâches, avec recherche dans le titre et filtre par statut."""
    rows = conn.execute("SELECT * FROM tasks WHERE deleted = 0 ORDER BY id").fetchall()
    tasks = []
    for row in rows:
        if status and row["status"] != status:
            continue
        if q and normalize_text(q) not in row["title"].lower():
            continue
        tasks.append(build_task(conn, row))
    return paginate(tasks, page, size)


@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int, conn: sqlite3.Connection = Depends(get_conn)):
    return build_task(conn, get_task_row(conn, task_id))


@router.post("", response_model=Task, status_code=201)
def create_task(payload: TaskCreate, conn: sqlite3.Connection = Depends(get_conn)):
    cursor = conn.execute(
        "INSERT INTO tasks (title, description, priority, due_date, created_at) "
        "VALUES (?, ?, ?, ?, ?)",
        (
            payload.title,
            payload.description,
            payload.priority,
            parse_due_date(payload.due_date),
            now_iso(),
        ),
    )
    task_id = cursor.lastrowid
    for name in payload.tags:
        tag_id = get_or_create_tag(conn, name)
        conn.execute(
            "INSERT OR IGNORE INTO task_tags (task_id, tag_id) VALUES (?, ?)",
            (task_id, tag_id),
        )
    conn.commit()
    return build_task(conn, get_task_row(conn, task_id))


@router.patch("/{task_id}", response_model=Task)
def update_task(task_id: int, payload: TaskUpdate, conn: sqlite3.Connection = Depends(get_conn)):
    row = get_task_row(conn, task_id)
    changes = payload.model_dump(exclude_unset=True)
    if "due_date" in changes:
        changes["due_date"] = parse_due_date(changes["due_date"])
    for field, value in changes.items():
        conn.execute(f"UPDATE tasks SET {field} = ? WHERE id = ?", (value, task_id))
    conn.commit()
    task = build_task(conn, get_task_row(conn, task_id))
    if changes.get("status") == Status.DONE and row["status"] != Status.DONE:
        notify_done(task)
    return task


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int, conn: sqlite3.Connection = Depends(get_conn)):
    get_task_row(conn, task_id)
    conn.execute("UPDATE tasks SET deleted = 1 WHERE id = ?", (task_id,))
    conn.commit()
