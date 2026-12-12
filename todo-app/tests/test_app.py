import pytest

from app import create_app


@pytest.fixture()
def client():
    app = create_app()
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_health_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_version_defaults_to_v1(client, monkeypatch):
    monkeypatch.delenv("APP_VERSION", raising=False)
    response = client.get("/version")
    assert response.status_code == 200
    assert response.get_json() == {"version": "v1"}


def test_get_todos_starts_empty(client):
    response = client.get("/todos")
    assert response.status_code == 200
    assert response.get_json() == []


def test_post_todo_creates_item_and_lists_it(client):
    response = client.post("/todos", json={"title": "Buy milk"})
    assert response.status_code == 201
    assert response.get_json() == {
        "id": 1,
        "title": "Buy milk",
        "done": False,
    }

    list_response = client.get("/todos")
    assert list_response.status_code == 200
    assert list_response.get_json() == [
        {"id": 1, "title": "Buy milk", "done": False}
    ]


@pytest.mark.parametrize("payload", [{}, {"title": ""}, {"title": "   "}])
def test_post_todo_without_a_valid_title_returns_400(client, payload):
    response = client.post("/todos", json=payload)
    assert response.status_code == 400
    assert response.get_json() == {"error": "title is required"}


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"PushToPod To Do" in response.data


def test_ids_increment(client):
    first = client.post("/todos", json={"title": "First"}).get_json()
    second = client.post("/todos", json={"title": "Second"}).get_json()
    assert first["id"] == 1
    assert second["id"] == 2
