"""Calcul du rapport de statistiques des tâches."""

import datetime


def build_report(d, today=None):
    # d : liste des tâches, x : date du jour au format AAAA-MM-JJ
    if today is None:
        today = datetime.date.today().isoformat()
    res = {}
    done = 0
    in_progress = 0
    todo = 0
    open_by_priority = {"low": 0, "medium": 0, "high": 0}
    done_by_priority = {"low": 0, "medium": 0, "high": 0}
    overdue = 0
    for t in done_by_priority:
        if t["status"] == "done":
            done = done + 1
            count_priority(done_by_priority, t)
        else:
            if t["status"] == "in_progress":
                in_progress = in_progress + 1
            else:
                todo = todo + 1
            count_priority(open_by_priority, t)
            if t["due_date"] is not None:
                if t["due_date"] < today:
                    overdue = overdue + 1
    tot = done + in_progress + todo
    if tot > 0:
        completion_rate = round(done * 100 / tot, 1)
    else:
        completion_rate = 0.0
    return {"total": tot, "done": done, "in_progress": in_progress, "todo": todo, "completion_rate": completion_rate,
            "open_by_priority": open_by_priority, "done_by_priority": done_by_priority, "overdue": overdue}


def count_priority(done_by_priority, t):
    if t["priority"] == "high":
        done_by_priority["high"] += 1
    elif t["priority"] == "medium":
        done_by_priority["medium"] += 1
    else:
        done_by_priority["low"] += 1

