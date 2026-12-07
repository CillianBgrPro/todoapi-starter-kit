"""Calcul du rapport de statistiques des tâches."""

import datetime


def calc(d, x=None):
    # d : liste des tâches, x : date du jour au format AAAA-MM-JJ
    if x is None:
        x = datetime.date.today().isoformat()
    res = {}
    n = 0
    n1 = 0
    n2 = 0
    p = {"low": 0, "medium": 0, "high": 0}
    p2 = {"low": 0, "medium": 0, "high": 0}
    o = 0
    for t in d:
        if t["status"] == "done":
            n = n + 1
            if t["priority"] == "high":
                p2["high"] = p2["high"] + 1
            elif t["priority"] == "medium":
                p2["medium"] = p2["medium"] + 1
            else:
                p2["low"] = p2["low"] + 1
        else:
            if t["status"] == "in_progress":
                n1 = n1 + 1
            else:
                n2 = n2 + 1
            if t["priority"] == "high":
                p["high"] = p["high"] + 1
            elif t["priority"] == "medium":
                p["medium"] = p["medium"] + 1
            else:
                p["low"] = p["low"] + 1
            if t["due_date"] is not None:
                if t["due_date"] < x:
                    o = o + 1
    tot = n + n1 + n2
    if tot > 0:
        r = round(n * 100 / tot, 1)
    else:
        r = 0.0
    res["total"] = tot
    res["done"] = n
    res["in_progress"] = n1
    res["todo"] = n2
    res["completion_rate"] = r
    res["open_by_priority"] = p
    res["done_by_priority"] = p2
    res["overdue"] = o
    return res
