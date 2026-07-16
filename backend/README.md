# Budget tracker — backend

FastAPI backend for the budget tracker app. Uses SQLModel (SQLAlchemy + Pydantic combined) and SQLite for now — easy to swap for PostgreSQL later by changing `DATABASE_URL`.

## Setup

1. Open this `backend` folder in VS Code.
2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy the example environment file and adjust if needed:
   ```bash
   cp .env.example .env
   ```

## Run the server

```bash
uvicorn app.main:app --reload
```

Then open:
- `http://localhost:8000` — confirms the API is running
- `http://localhost:8000/docs` — interactive Swagger UI where you can test every route without writing any frontend code yet

## What's here

```
app/
  main.py         entry point, wires everything together
  config.py       loads environment variables
  database.py     database engine + session setup
  models.py       SQLModel tables + request/response schemas
  auth.py         password hashing + JWT helpers
  routers/
    auth.py         /auth/signup, /auth/login
    categories.py   /categories CRUD
    transactions.py /transactions CRUD
```

`budgets` (monthly spending limits) isn't scaffolded yet — add it the same way as `categories` once auth + transactions feel solid.

## Try it out

1. Go to `/docs`
2. `POST /auth/signup` with an email + password
3. `POST /auth/login` with the same credentials (use the "Authorize" button at the top of `/docs` to paste in the returned token)
4. `POST /categories/` to create a category (e.g. `{"name": "Groceries", "type": "expense"}`)
5. `POST /transactions/` to log a transaction against that category
6. `GET /transactions/` to see it come back
