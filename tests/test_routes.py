
import pytest

from app import create_app, db


@pytest.fixture
def client():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "SQLALCHEMY_TRACK_MODIFICATIONS": False,
    })

    with app.app_context():
        db.create_all()

        with app.test_client() as test_client:
            yield test_client

        db.session.remove()
        db.drop_all()


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json["message"] == "Welcome to the DevOps Task Manager API"


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {
        "status": "healthy",
        "database": "connected"
    }


def test_list_tasks_empty(client):
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json == []


def test_create_task(client):
    response = client.post("/tasks", json={
        "title": "Test automated deployment",
        "description": "Verify task creation",
    })

    assert response.status_code == 201
    assert response.json["title"] == "Test automated deployment"
    assert response.json["description"] == "Verify task creation"
    assert response.json["status"] == "pending"


def test_create_task_without_title(client):
    response = client.post("/tasks", json={
        "description": "This task has no title"
    })

    assert response.status_code == 400
    assert response.json["error"] == "A task title is required"


def test_create_task_with_long_title(client):
    response = client.post("/tasks", json={
        "title": "A" * 151
    })

    assert response.status_code == 400


def test_get_task(client):
    create_response = client.post("/tasks", json={
        "title": "Retrieve this task"
    })

    task_id = create_response.json["id"]

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json["title"] == "Retrieve this task"


def test_get_nonexistent_task(client):
    response = client.get("/tasks/999")

    assert response.status_code == 404
    assert response.json["error"] == "Task not found"


def test_update_task(client):
    create_response = client.post("/tasks", json={
        "title": "Original title"
    })

    task_id = create_response.json["id"]

    response = client.put(f"/tasks/{task_id}", json={
        "title": "Updated title",
        "status": "completed"
    })

    assert response.status_code == 200
    assert response.json["title"] == "Updated title"
    assert response.json["status"] == "completed"


def test_update_task_with_invalid_status(client):
    create_response = client.post("/tasks", json={
        "title": "Task with invalid status"
    })

    task_id = create_response.json["id"]

    response = client.put(f"/tasks/{task_id}", json={
        "status": "cancelled"
    })

    assert response.status_code == 400
    assert response.json["error"] == "Invalid task status"


def test_delete_task(client):
    create_response = client.post("/tasks", json={
        "title": "Delete this task"
    })

    task_id = create_response.json["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json["message"] == "Task deleted successfully"

    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 404
