#!/bin/bash
echo "Starting development services..."

# Build and start docker containers in detached mode
docker-compose -f ./infrastructure/docker/docker-compose.dev.yml up --build -d

# Wait for the backend container to be up and running
echo "Waiting for services to initialize..."
sleep 10

# Run database migrations
echo "Running database migrations..."
docker-compose -f ./infrastructure/docker/docker-compose.dev.yml exec backend alembic upgrade head

echo "Development environment is ready!"
echo "API running at http://localhost:8000"
echo "API Docs at http://localhost:8000/docs"