# Hello World API — Session 4: Backend & Web Servers

A minimal FastAPI web server built for the Summer Internship Program 2026,
Session 4. It demonstrates what a web server is, and how real teams ship
code: branches → Pull Requests → CI checks → merge → auto-deploy.

## Run it locally

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open:

- http://127.0.0.1:8000 — Hello World
- http://127.0.0.1:8000/docs — interactive API docs, auto-generated from the code

## The endpoints (Slide 15)

| Method | Route           | Demonstrates              |
|--------|-----------------|---------------------------|
| GET    | `/`             | Hello World               |
| GET    | `/hello/{name}` | Path parameter            |
| GET    | `/greet`        | Query parameter           |
| POST   | `/interns`      | Request body + validation |
| GET    | `/todos`        | A list of resources       |

## Run the tests

```bash
pytest -v
```

## CI/CD — how code gets to production (Slides 7–8)

1. Create a feature branch off `main`
2. Write code, commit in small chunks
3. Push the branch
4. Open a Pull Request
5. **CI**: GitHub Actions ([.github/workflows/ci.yml](.github/workflows/ci.yml))
   automatically runs the tests on every push and PR. A red ❌ blocks the
   merge; a green ✅ means the checks passed.
6. **CD**: when the PR merges to `main`, Render ([render.yaml](render.yaml))
   automatically pulls the new code and deploys it. No human presses a
   "deploy" button.

Bugs get caught twice before they reach production: once by the automated
checks, once by a human reviewer.

## Take-home exercise (Slide 17)

Open [exercise_starter.py](exercise_starter.py) and build:

1. `GET /` — returns a Hello World message
2. `GET /hello/{name}` — greets a specific person
3. `GET /square/{number}` — returns a number's square
4. `POST /signup` — accepts a name + role and welcomes them

Bonus: design one endpoint of your own — a joke generator, a calculator, anything.

More: https://fastapi.tiangolo.com/tutorial
