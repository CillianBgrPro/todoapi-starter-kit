def create(client, **fields):
    payload = {"title": "Tâche de test", **fields}
    response = client.post("/tasks", json=payload)
    assert response.status_code == 201
    return response.json()


def test_create_task(client):
    task = create(client, title="Faire les courses")
    assert task["title"] == "Faire les courses"
    assert task["status"] == "todo"
    assert task["priority"] == "medium"


def test_create_task_requires_title(client):
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422


def test_create_task_with_french_date(client):
    task = create(client, due_date="15/03/2026")
    assert task["due_date"] == "2026-03-15"


def test_get_unknown_task_returns_404(client):
    assert client.get("/tasks/999").status_code == 404


def test_list_tasks_is_paginated(client):
    for i in range(25):
        create(client, title=f"Tâche {i}")
    page = client.get("/tasks", params={"page": 2, "size": 10}).json()
    assert len(page["items"]) == 10
    assert page["total"] == 25
    assert page["pages"] == 3
    assert page["items"][0]["title"] == "Tâche 10"


def test_filter_by_status(client):
    first = create(client, title="Première")
    create(client, title="Deuxième")
    client.patch(f"/tasks/{first['id']}", json={"status": "done"})
    page = client.get("/tasks", params={"status": "done"}).json()
    assert [task["title"] for task in page["items"]] == ["Première"]


def test_search_in_title(client):
    create(client, title="Faire les courses")
    create(client, title="Configurer la CI")
    page = client.get("/tasks", params={"q": "courses"}).json()
    assert [task["title"] for task in page["items"]] == ["Faire les courses"]


def test_update_task(client):
    task = create(client)
    response = client.patch(f"/tasks/{task['id']}", json={"priority": "high"})
    assert response.status_code == 200
    assert response.json()["priority"] == "high"


def test_delete_task_hides_it(client):
    task = create(client)
    assert client.delete(f"/tasks/{task['id']}").status_code == 204
    assert client.get(f"/tasks/{task['id']}").status_code == 404
    assert client.get("/tasks").json()["total"] == 0
