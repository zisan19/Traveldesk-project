FROM python:3.13.7 AS builder

WORKDIR /app

RUN python -m venv /app/.venv
ENV PATH="/app/.venv/bin:$PATH"

COPY pyproject.toml .

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir \
    "fastapi[standard]" \
    "sqlalchemy[asyncio]" \
    asyncpg \
    alembic \
    pydantic-settings \
    "python-jose[cryptography]" \
    "passlib[bcrypt]" \
    email-validator

FROM python:3.13.7

RUN groupadd --system app && useradd --system --gid app --create-home app

WORKDIR /app

COPY --from=builder /app/.venv /app/.venv

ENV PATH="/app/.venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

COPY --chown=app:app app/ ./app/
COPY --chown=app:app alembic.ini ./alembic.ini
COPY --chown=app:app alembic/ ./alembic/

USER app

EXPOSE 8000

CMD ["fastapi", "run", "app/main.py", "--host", "0.0.0.0", "--port", "8000"]