#!/bin/bash
set -e

echo "Resetting maintenance database..."

# Stop and remove containers
docker-compose down

# Remove the database volume to start fresh
docker volume rm $(docker-compose config --volumes | grep postgres) 2>/dev/null || true

echo "Starting fresh database..."

# Start only the database service
docker-compose up -d db

# Wait for database to be ready
echo "Waiting for database to initialize..."
sleep 10

# Check if database is ready
until docker-compose exec db pg_isready -U maintenance_user -d maintenance_db; do
  echo "Waiting for database to be ready..."
  sleep 2
done

echo "Database reset complete!"
echo "You can now run: docker-compose up -d"