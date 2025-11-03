#!/bin/bash

set -e

echo "Waiting for Redis..."
until nc -z redis 6379; do
  sleep 1
done
echo "Redis is up."

echo "Waiting for Postgres..."
until nc -z db 5432; do
  sleep 1
done
echo "Postgres is up."

echo "Starting Celery Beat Scheduler..."
exec celery -A app.celery_config.celery beat --loglevel=info
