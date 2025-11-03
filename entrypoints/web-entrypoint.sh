#!/bin/bash

set -e

# Wait for Redis to be ready
echo "Waiting for Redis..."
until nc -z redis 6379; do
  sleep 1
done
echo "Redis is up."

# Wait for Postgres to be ready
echo "Waiting for Postgres..."
until nc -z db 5432; do
  sleep 1
done
echo "Postgres is up"

alembic upgrade head

exec uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
