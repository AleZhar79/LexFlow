# LexFlow

**Legal Project Management System** — a Django + DRF backend for law firms and in-house legal teams to manage matters, tasks, counterparties, documents, deadlines and reminders.

Built as a portfolio project demonstrating production-grade Django REST Framework patterns: JWT auth, OpenAPI/Swagger, filtering, pagination, nested resources, pytest test coverage, Docker, and CI.

---

## Features

- **Projects → Tasks → Subtasks** hierarchy (one level of nesting, validated server-side)
- **Counterparties & Contacts** — companies, individuals, government bodies with primary contacts
- **Assignees** — multiple users per task with roles (admin / lawyer / paralegal / viewer)
- **Deadlines & Reminders** — in-app / email / push, with `/upcoming` endpoint
- **Attachments** — documents and correspondence attached to projects or tasks
- **Tags, Statuses, Priorities** — full filtering and search across all entities
- **Calendar & Gantt** endpoints — ready-to-consume payloads for any frontend
- **JWT authentication** (access + refresh + rotation) via `djangorestframework-simplejwt`
- **OpenAPI 3** docs at `/api/docs/` (Swagger UI) and `/api/redoc/` (ReDoc)
- **Pagination, filtering, search, ordering** out of the box on every list endpoint
- **Pytest** test suite with `APIClient` + JWT fixtures
- **Docker + docker-compose** with PostgreSQL
- **GitHub Actions CI** — lint (ruff) + migrations check + tests with coverage

---

## Tech Stack

| Layer        | Technology                              |
|--------------|------------------------------------------|
| Language     | Python 3.12                              |
| Framework    | Django 5.0 + Django REST Framework 3.15  |
| Auth         | SimpleJWT (Bearer tokens)                |
| Database     | PostgreSQL 16 (SQLite fallback for dev)  |
| API Docs     | drf-spectacular (OpenAPI 3)              |
| Filtering    | django-filter                            |
| Tests        | pytest-django, pytest-cov                |
| Lint         | ruff                                     |
| Container    | Docker + docker-compose                  |
| CI           | GitHub Actions                           |

---

## Quick Start

### Option A — Docker (recommended)

```bash
git clone https://github.com/AleZhar79/LexFlow.git
cd LexFlow
docker compose up --build
```

API will be available at <http://localhost:8000/api/docs/>.

Create a superuser:

```bash
docker compose exec web python manage.py createsuperuser
```

### Option B — Local Python

```bash
git clone https://github.com/AleZhar79/LexFlow.git
cd LexFlow
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

---

## API Overview

All endpoints are under `/api/v1/` and require a JWT `Authorization: Bearer <token>` header (except registration and token endpoints).

### Authentication

| Method | Endpoint                       | Description                |
|--------|--------------------------------|----------------------------|
| POST   | `/api/v1/users/register/`      | Register new user          |
| POST   | `/api/auth/token/`             | Obtain access + refresh    |
| POST   | `/api/auth/token/refresh/`     | Refresh access token       |
| POST   | `/api/auth/token/verify/`      | Verify token validity      |
| GET    | `/api/v1/users/me/`            | Current user profile       |

### Core Resources

| Resource        | Endpoint                             |
|-----------------|--------------------------------------|
| Users           | `/api/v1/users/`                     |
| Projects        | `/api/v1/projects/`                  |
| Tasks           | `/api/v1/tasks/`                     |
| Counterparties  | `/api/v1/counterparties/`            |
| Contacts        | `/api/v1/contacts/`                  |
| Attachments     | `/api/v1/attachments/`               |
| Tags            | `/api/v1/tags/`                      |
| Reminders       | `/api/v1/reminders/`                 |

### Custom Actions

| Method | Endpoint                                         | Description                          |
|--------|--------------------------------------------------|--------------------------------------|
| GET    | `/api/v1/projects/{id}/gantt/`                   | Project data for Gantt chart         |
| GET    | `/api/v1/projects/calendar/`                     | All projects with deadlines          |
| POST   | `/api/v1/tasks/{id}/complete/`                   | Mark task as done                    |
| GET    | `/api/v1/tasks/{id}/subtasks/`                   | List subtasks of a task              |
| GET    | `/api/v1/reminders/upcoming/`                    | My upcoming reminders                |

### Example: create a project

```bash
TOKEN=$(curl -s -X POST http://localhost:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"admin"}' | jq -r .access)

curl -X POST http://localhost:8000/api/v1/projects/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Acquisition of TargetCo",
    "code": "LEX-2026-001",
    "priority": "high",
    "status": "active",
    "deadline": "2026-09-30"
  }'
```

---

## Data Model

```
User ──┬── owns ───► Project ──┬── has ──► Task ──┬── has ──► Subtask (Task with parent)
       └── member ─►           ├── has ──► Attachment
                               ├── has ──► Reminder
                               ├── tagged ► Tag
                               └── involves ► Counterparty ──► Contact
```

Key constraints:

- Subtasks must belong to the same project as their parent.
- Maximum subtask depth = 1 (no grandchildren).
- Attachments must reference either a project or a task.
- Reminders can target a project, a task, or be standalone for a user.

---

## Testing

```bash
pytest                       # run all tests
pytest --cov=apps            # with coverage report
pytest tests/test_tasks.py   # single file
```

Test fixtures (in `tests/conftest.py`):

- `user` — a default lawyer user
- `api_client` — unauthenticated DRF `APIClient`
- `auth_client` — JWT-authenticated client

---

## Project Structure

```
LexFlow/
├── config/                  # Django settings, urls, wsgi
├── apps/
│   ├── users/               # Custom User + JWT integration
│   ├── projects/            # Projects + Gantt/Calendar endpoints
│   ├── tasks/               # Tasks + Subtasks
│   ├── counterparties/      # Companies, individuals, contacts
│   ├── attachments/         # Files attached to projects/tasks
│   ├── tags/                # Reusable labels
│   └── reminders/           # Deadlines and notifications
├── tests/                   # pytest suite
├── .github/workflows/ci.yml # GitHub Actions
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

---

## Roadmap

- [ ] Celery + Redis for async reminder dispatch
- [ ] Per-object permissions (only project members can edit tasks)
- [ ] Audit log (django-simple-history)
- [ ] WebSocket notifications via Django Channels
- [ ] Full-text search via PostgreSQL `tsvector`
- [ ] Frontend (React + react-gantt-task)
- [ ] Mobile app (React Native, consuming this REST API)

---

## License

MIT — see [LICENSE](LICENSE).

---

## Author

**Aleksei Zharikov** — Legal professional & Python developer.
Built as the third major portfolio project demonstrating Django + DRF mastery.
