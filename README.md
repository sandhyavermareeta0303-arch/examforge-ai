# ExamForge AI

ExamForge AI is a production-oriented starter platform for generating question banks, quizzes, and formatted sample papers from academic documents using a retrieval-augmented generation pipeline.

## Folder Structure

```text
ExamForge/
  backend/
    app/
      api/
      core/
      db/
      models/
      schemas/
      services/
        agent/
        generation/
        ingestion/
        retrieval/
        storage/
    scripts/
    storage/
    requirements.txt
  frontend/
    app/
    components/
    lib/
  docs/
  infra/
```

## Setup

1. Create and activate a Python virtual environment in `backend`.
2. Install dependencies with `pip install -r requirements.txt`.
3. Copy `backend/.env.example` to `backend/.env` and fill in database and OpenAI credentials.
4. Create a PostgreSQL database named `examforge`.
5. Apply `infra/schema.sql`, or let SQLAlchemy create tables on app startup.
6. Optionally install Tesseract OCR and set `TESSERACT_CMD`.
7. Start the backend with `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000` from `backend`.
8. Seed demo data with `python scripts/seed.py`.
9. In `frontend`, install dependencies with `npm install`.
10. Start the frontend with `npm run dev`.

## Minimal Local LLM Setup

For a small fully local setup, use Ollama with one chat model and one embedding model:

1. Install Ollama from `https://ollama.com/download`.
2. Pull a lightweight chat model:
   `ollama pull qwen2.5:3b`
3. Pull an embedding model:
   `ollama pull nomic-embed-text`
4. Set these values in `backend/.env`:

```env
DATABASE_URL=sqlite:///./examforge_local.db
OPENAI_API_KEY=ollama
OPENAI_BASE_URL=http://127.0.0.1:11434/v1
OPENAI_MODEL=qwen2.5:3b
OPENAI_EMBEDDING_MODEL=nomic-embed-text
```

This project uses the OpenAI client, and Ollama's OpenAI-compatible local API is enough for minimum local generation plus embeddings.
The dedicated local setup guide is in [local-llm-setup.md](c:\Users\Manish\Desktop\ExamForge\docs\local-llm-setup.md).

## Role-Based Access Control

ExamForge ships with four roles. Run `python scripts/seed.py` from `backend` to seed all of them.

| Role    | Username  | Password         | What they can do                                          |
| ------- | --------- | ---------------- | --------------------------------------------------------- |
| admin   | `admin`   | `ExamForge@123`  | Everything: manage users, content, system, admin console. |
| teacher | `teacher` | `Teacher@123`    | Create courses/subjects, upload docs, generate papers.    |
| student | `student` | `Student@123`    | Browse catalog, generate practice papers.                 |
| staff   | `staff`   | `Staff@123`      | Upload, scan, and index documents.                        |

Sign in via the unified login page:

- `http://127.0.0.1:3000/login`

Admins additionally get:

- `http://127.0.0.1:3000/admin`         — admin console
- `http://127.0.0.1:3000/admin/users`   — user management

### Auth API

- `POST /api/auth/login`            — returns `{ access_token, user }`
- `GET  /api/auth/me`               — current user (Bearer token)
- `GET  /api/auth/users`            — list users (admin)
- `POST /api/auth/users`            — create user (admin)
- `PATCH /api/auth/users/{id}`     — update user (admin)
- `DELETE /api/auth/users/{id}`    — delete user (admin)

## Key Endpoints

- `POST /api/admin/login`
- `GET /api/admin/overview`
- `GET /api/admin/courses`
- `GET /api/admin/documents`
- `GET /api/admin/generated-papers`
- `GET /api/system/llm-status`
- `GET /api/courses`
- `POST /api/courses`
- `POST /api/subjects`
- `GET /api/documents`
- `POST /api/documents/upload`
- `POST /api/documents/scan`
- `POST /api/fetch-documents`
- `POST /api/generate-questions`
- `POST /api/generate-paper`

## Frontend Workspace

The Next.js starter now includes:

- local LLM status visibility
- document upload from the browser
- local folder scan submission
- sample paper generation and PDF download
