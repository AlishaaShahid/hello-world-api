"""
TAKE-HOME EXERCISE — Build Your Own Hello World API (Slide 17)

Fill in the four endpoints below, then run:
    uvicorn exercise_starter:app --reload

Test your work at http://127.0.0.1:8000/docs

Bonus: design and build one endpoint of your own —
a joke generator, a calculator, anything!
"""

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="My First API")


# 1. GET / — return a Hello World message
@app.get("/")
def read_root():
    # TODO: return a dict like {"message": "..."}
    ...


# 2. GET /hello/{name} — greet a specific person
# TODO: write this endpoint (hint: path parameter)


# 3. GET /square/{number} — return a number's square
# TODO: write this endpoint (hint: type-hint number as int
#       and FastAPI validates it for you)


# 4. POST /signup — accept a name + role and welcome them
class Signup(BaseModel):
    name: str
    role: str


# TODO: write this endpoint (hint: take a Signup as the argument)


# BONUS: your own endpoint goes here!
