from app.services.report import build_report


def task(status="todo", priority="medium", due_date=None):
    return {"status": status, "priority": priority, "due_date": due_date}


def test_empty_list():
    report = build_report([], "2026-01-15")
    assert report["total"] == 0
    assert report["completion_rate"] == 0.0


def test_counts_by_status():
    tasks = [task("done"), task("done"), task("in_progress"), task("todo")]
    report = build_report(tasks, "2026-01-15")
    assert report["total"] == 4
    assert report["done"] == 2
    assert report["in_progress"] == 1
    assert report["todo"] == 1
    assert report["completion_rate"] == 50.0


def test_counts_by_priority():
    tasks = [task("done", "high"), task("todo", "high"), task("todo", "low")]
    report = build_report(tasks, "2026-01-15")
    assert report["done_by_priority"] == {"low": 0, "medium": 0, "high": 1}
    assert report["open_by_priority"] == {"low": 1, "medium": 0, "high": 1}


def test_overdue_ignores_done_tasks():
    tasks = [
        task("todo", due_date="2026-01-10"),
        task("in_progress", due_date="2026-01-14"),
        task("todo", due_date="2026-01-20"),
        task("done", due_date="2026-01-01"),
    ]
    assert build_report(tasks, "2026-01-15")["overdue"] == 2


def test_stats_endpoint(client):
    client.post("/tasks", json={"title": "A"})
    client.post("/tasks", json={"title": "B"})
    stats = client.get("/stats").json()
    assert stats["total"] == 2
    assert stats["todo"] == 2
