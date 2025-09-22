from app.entities.items.model import Item
from fastapi.testclient import TestClient


def test_register_user(client: TestClient):
    response = client.post(
        "/api/users/register",
        json={
            "name": "newuser",
            "email": "newuser@example.com",
            "password": "newpassword",
        },
    )
    assert response.status_code in (200, 201)
    data = response.json()
    assert data.get("email") == "newuser@example.com"


def test_login_user(client: TestClient):
    # ensure a user exists (use register)
    r = client.post(
        "/api/users/register",
        json={"name": "u2", "email": "u2@example.com", "password": "pw"},
    )
    assert r.status_code in (200, 201)
    login = client.post(
        "/api/users/login", json={"email": "u2@example.com", "password": "pw"}
    )
    assert login.status_code == 200
    assert "access_token" in login.json()


def test_create_item_requires_auth(client: TestClient):
    # without auth should fail (401 or 403 depending on your app)
    r = client.post(
        "/api/items/", json={"title": "A", "description": "d", "type": "pet"}
    )
    assert r.status_code in (401, 403)


def test_create_item(auth_client: TestClient):
    r = auth_client.post(
        "/api/items/",
        json={"title": "New Pet", "description": "A lovely pet", "type": "pet"},
    )
    assert r.status_code in (200, 201)
    data = r.json()
    assert data["title"] == "New Pet"


def test_get_items(auth_client: TestClient, seed_items):
    r = auth_client.get("/api/items/")
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    # pelo menos os seed items estão presentes
    titles = [it["title"] for it in data]
    for s in seed_items:
        assert s.title in titles


def test_get_item_by_id(auth_client: TestClient, db_session):
    # cria item usando sessão direta
    it = Item(title="ByID", description="desc", type="pet")
    db_session.add(it)
    db_session.commit()
    db_session.refresh(it)

    r = auth_client.get(f"/api/items/{it.id}")
    assert r.status_code == 200
    assert r.json()["title"] == "ByID"


def test_update_item(auth_client: TestClient, db_session):
    it = Item(title="ToUpdate", description="old", type="pet")
    db_session.add(it)
    db_session.commit()
    db_session.refresh(it)

    r = auth_client.put(
        f"/api/items/{it.id}",
        json={"title": "Updated", "description": "new", "type": "pet"},
    )
    assert r.status_code == 200
    assert r.json()["title"] == "Updated"


def test_delete_item(auth_client: TestClient, db_session):
    it = Item(title="ToDelete", description="x", type="pet")
    db_session.add(it)
    db_session.commit()
    db_session.refresh(it)

    r = auth_client.delete(f"/api/items/{it.id}")
    # dependendo da implementação do endpoint: 200/204
    assert r.status_code in (200, 204)
    # se 200 retornou JSON do objeto, opcionalmente verificar
    # garante que leitura depois falha
    r2 = auth_client.get(f"/api/items/{it.id}")
    assert r2.status_code == 404


def test_item_not_found(auth_client: TestClient):
    r = auth_client.get("/api/items/99999")
    assert r.status_code == 404


def test_create_item_invalid_data(auth_client: TestClient):
    r = auth_client.post(
        "/api/items/", json={"title": "", "description": "desc", "type": "pet"}
    )
    # validação pydantic -> 422
    assert r.status_code == 422
