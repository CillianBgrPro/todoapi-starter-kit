def test_create_and_list_tags(client):
    client.post("/tags", json={"name": "urgent", "color": "#ff0000"})
    client.post("/tags", json={"name": "cours"})
    names = [tag["name"] for tag in client.get("/tags").json()]
    assert names == ["cours", "urgent"]


def test_duplicate_tag_is_refused(client):
    client.post("/tags", json={"name": "urgent"})
    assert client.post("/tags", json={"name": "urgent"}).status_code == 409


def test_update_tag(client):
    tag = client.post("/tags", json={"name": "perso"}).json()
    response = client.patch(f"/tags/{tag['id']}", json={"color": "#00ff00"})
    assert response.json()["color"] == "#00ff00"


def test_delete_tag(client):
    tag = client.post("/tags", json={"name": "admin"}).json()
    assert client.delete(f"/tags/{tag['id']}").status_code == 204
    assert client.get(f"/tags/{tag['id']}").status_code == 404
