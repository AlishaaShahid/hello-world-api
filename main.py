"""
Session 4 — Introduction to Backend & Web Servers
A minimal FastAPI web server: the five endpoints from the live demo.

Run it:
    uvicorn main:app --reload

Then open:
    http://127.0.0.1:8000        -> Hello World
    http://127.0.0.1:8000/docs   -> interactive, auto-generated API docs
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Intern Hello World API",
    description="Session 4 demo: how a web server turns requests into responses.",
    version="1.0.0",
)


# 1. GET /  — the simplest possible endpoint: Hello World
@app.get("/")
def read_root():
    return {"message": "Hello, World!"}


# 2. GET /hello/{name} — a PATH parameter: the value is part of the URL itself
#    e.g. GET /hello/Ayesha -> {"message": "Hello, Ayesha!"}
@app.get("/hello/{name}")
def hello_name(name: str):
    return {"message": f"Hello, {name}!"}


# 3. GET /greet — a QUERY parameter: comes after the ? in the URL
#    e.g. GET /greet?name=Ali&excited=true -> {"message": "Hello, Ali!!!"}
@app.get("/greet")
def greet(name: str = "stranger", excited: bool = False):
    punctuation = "!!!" if excited else "."
    return {"message": f"Hello, {name}{punctuation}"}


# 4. POST /interns — a REQUEST BODY with validation.
#    FastAPI uses this Pydantic model (plain Python type hints!) to
#    validate incoming JSON automatically: wrong types -> 422 error, for free.
class Intern(BaseModel):
    name: str
    team: str
    weeks_remaining: int


@app.post("/interns", status_code=201)
def create_intern(intern: Intern):
    return {
        "message": f"Welcome aboard, {intern.name}!",
        "team": intern.team,
        "weeks_remaining": intern.weeks_remaining,
    }


# Bonus: GET /health — a "health check". Deploy platforms ping this
# to know the server is alive. Added via a feature branch + PR to
# demonstrate the real workflow (Slide 7).
@app.get("/health")
def health():
    return {"status": "ok"}


# 5. GET /todos — a LIST of resources (what most real endpoints return)
TODOS = [
    {"id": 1, "task": "Pick up a Jira ticket", "done": True},
    {"id": 2, "task": "Create a feature branch", "done": True},
    {"id": 3, "task": "Open a Pull Request", "done": False},
    {"id": 4, "task": "Watch CI checks pass", "done": False},
    {"id": 5, "task": "Merge and auto-deploy", "done": False},
]


@app.get("/todos")
def list_todos():
    return {"todos": TODOS, "count": len(TODOS)}
