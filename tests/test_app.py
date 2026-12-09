import pytest

from app.main import create_app


@pytest.fixture
def client():
    # A brand-new app (and empty task list) for every test.
    return create_app().test_client()


def test_health_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_task_list_starts_empty(client):
    assert client.get("/tasks").get_json() == []


def test_add_task(client):
    response = client.post("/tasks", json={"title": "Learn CI/CD"})
    assert response.status_code == 201
    assert response.get_json() == {"id": 1, "title": "Learn CI/CD", "done": False}
    assert len(client.get("/tasks").get_json()) == 1


def test_add_task_without_title_is_rejected(client):
    response = client.post("/tasks", json={"title": "   "})
    assert response.status_code == 400


def test_complete_task(client):
    client.post("/tasks", json={"title": "Write a pipeline"})
    response = client.post("/tasks/1/done")
    assert response.status_code == 200
    assert response.get_json()["done"] is True


def test_complete_missing_task_returns_404(client):
    assert client.post("/tasks/99/done").status_code == 404


import sys

def test_only_new_python():
    assert sys.version_info >= (3, 12)