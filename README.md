# TravelDesk Backend

Backend-only API for a rebrandable tour agency management platform. Built in the style of the supplied `liveProject` (FastAPI + async SQLAlchemy + PostgreSQL + Pydantic Settings + Alembic), with JWT auth and CRUD workflow patterns from the supplied `Mid` project.

## Included
- Agency registration and JWT login
- Roles: `admin` and `staff` (registration creates the first admin)
- Agency-scoped destinations and customer inquiries
- Destination CRUD and district / maximum-price filters
- Inquiry creation, listing and status management
- PostgreSQL, Alembic, Docker Compose, centralized errors

## Excluded
MCP, RAG, pgvector, LLM/chat, video, frontend and UI.

## Run locally
1. Create and activate a virtual environment.
2. Install: `pip install -e .`
3. Copy `.env.example` to `.env` and set a strong `JWT_SECRET`.
4. Start PostgreSQL and create the `traveldesk` database.
5. Run migrations: `alembic revision --autogenerate -m "initial schema"` then `alembic upgrade head`.
6. Start API: `fastapi dev app/main.py`
7. Optional demo data: `python -m scripts.seed`

Or use Docker Compose after copying `.env.example` to `.env`:
`docker compose up --build`

API docs: http://localhost:8000/docs

## Main endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/auth/register` | Register agency + first admin |
| POST | `/api/v1/auth/login` | Login and receive JWT |
| GET | `/api/v1/destinations` | List/filter agency destinations |
| POST | `/api/v1/destinations` | Create destination (admin) |
| GET | `/api/v1/destinations/{id}` | Destination details |
| PATCH | `/api/v1/destinations/{id}` | Update destination (admin) |
| DELETE | `/api/v1/destinations/{id}` | Delete destination (admin) |
| POST | `/api/v1/inquiries` | Create customer inquiry |
| GET | `/api/v1/inquiries` | List agency inquiries |
| PATCH | `/api/v1/inquiries/{id}/status` | Update inquiry status (admin) |
| GET | `/health` | Health check |

All destination and inquiry reads/writes are scoped by the authenticated user's `agency_id`.

## Important implementation note
This is a compact starter backend. Before production, add refresh tokens, rate limiting, audit logs, phone/email verification, pagination, stronger role-management workflows, tests, and deployment secrets management. The demo seed creates a demo agency and destinations only; register an agency through the API to create its admin account.
