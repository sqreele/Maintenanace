#!/bin/bash
set -e

# Wait for database to be ready
echo "Waiting for database to be ready..."
until nc -z db 5432; do
  echo "PostgreSQL is unavailable - sleeping"
  sleep 2
done
echo "PostgreSQL is up - checking database connection..."

# Wait for database to accept connections to the specific database
until PGPASSWORD=maintenance_pass psql -h db -U maintenance_user -d maintenance_db -c '\q'; do
  echo "Waiting for maintenance_db database to be available..."
  sleep 2
done
echo "Database maintenance_db is ready!"

# Run database migrations
echo "Running database migrations..."
alembic upgrade head

# Start the application
echo "Starting FastAPI application..."
exec "$@" 