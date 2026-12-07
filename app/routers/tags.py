"""Routes de gestion des tags."""

import sqlite3

from fastapi import APIRouter, Depends, HTTPException

from app.db import get_conn
from app.schemas import Tag, TagCreate, TagUpdate

router = APIRouter(prefix="/tags", tags=["tags"])


def get_tag_row(conn: sqlite3.Connection, tag_id: int) -> sqlite3.Row:
    row = conn.execute("SELECT * FROM tags WHERE id = ?", (tag_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Tag introuvable")
    return row


def tag_to_dict(row: sqlite3.Row) -> dict:
    return {"id": row["id"], "name": row["name"], "color": row["color"]}


@router.get("", response_model=list[Tag])
def list_tags(conn: sqlite3.Connection = Depends(get_conn)):
    rows = conn.execute("SELECT * FROM tags ORDER BY name").fetchall()
    return [tag_to_dict(row) for row in rows]


@router.get("/{tag_id}", response_model=Tag)
def get_tag(tag_id: int, conn: sqlite3.Connection = Depends(get_conn)):
    return tag_to_dict(get_tag_row(conn, tag_id))


@router.post("", response_model=Tag, status_code=201)
def create_tag(payload: TagCreate, conn: sqlite3.Connection = Depends(get_conn)):
    existing = conn.execute("SELECT id FROM tags WHERE name = ?", (payload.name,)).fetchone()
    if existing is not None:
        raise HTTPException(status_code=409, detail="Ce tag existe déjà")
    cursor = conn.execute(
        "INSERT INTO tags (name, color) VALUES (?, ?)", (payload.name, payload.color)
    )
    conn.commit()
    return tag_to_dict(get_tag_row(conn, cursor.lastrowid))


@router.patch("/{tag_id}", response_model=Tag)
def update_tag(tag_id: int, payload: TagUpdate, conn: sqlite3.Connection = Depends(get_conn)):
    get_tag_row(conn, tag_id)
    changes = payload.model_dump(exclude_unset=True)
    for field, value in changes.items():
        conn.execute(f"UPDATE tags SET {field} = ? WHERE id = ?", (value, tag_id))
    conn.commit()
    return tag_to_dict(get_tag_row(conn, tag_id))


@router.delete("/{tag_id}", status_code=204)
def delete_tag(tag_id: int, conn: sqlite3.Connection = Depends(get_conn)):
    get_tag_row(conn, tag_id)
    conn.execute("DELETE FROM tags WHERE id = ?", (tag_id,))
    conn.commit()
