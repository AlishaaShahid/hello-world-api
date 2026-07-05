"""
Tests for the demo API.

These are what CI runs on every push (Slide 8):
"CI: every push auto-runs tests, linting, and a build —
 catches problems before a human even looks."
"""

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_hello_world():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}


def test_hello_name_path_param():
    response = client.get("/hello/Ayesha")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Ayesha!"}


def test_greet_query_params():
    response = client.get("/greet", params={"name": "Ali", "excited": True})
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Ali!!!"}


def test_greet_defaults():
    response = client.get("/greet")
    assert response.json() == {"message": "Hello, stranger."}


def test_create_intern():
    response = client.post(
        "/interns",
        json={"name": "Sara", "team": "Backend", "weeks_remaining": 8},
    )
    assert response.status_code == 201
    assert response.json()["message"] == "Welcome aboard, Sara!"


def test_create_intern_validation():
    # weeks_remaining is not an int -> FastAPI rejects it with 422
    response = client.post(
        "/interns",
        json={"name": "Sara", "team": "Backend", "weeks_remaining": "soon"},
    )
    assert response.status_code == 422


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_todos():
    response = client.get("/todos")
    assert response.status_code == 200
    body = response.json()
    assert body["count"] == len(body["todos"]) == 5
