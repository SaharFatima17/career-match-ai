# Career Match AI

## Run locally

1. Copy `backend/.env.example` to `backend/.env` and set `JWT_SECRET_KEY` to a unique secret.
2. Copy `frontend/.env.example` to `frontend/.env.local`.
3. Run `docker compose up --build`.
4. Open `http://localhost:3000`; API documentation is at `http://localhost:8000/docs`.

The application runs without an OpenAI key using deterministic matching and explanations. Add `OPENAI_API_KEY` to enable AI-generated explanations.

For production, run database schema changes with `cd backend && alembic revision --autogenerate -m "description" && alembic upgrade head`.
