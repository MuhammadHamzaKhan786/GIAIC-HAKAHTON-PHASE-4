#!/bin/bash

# FastAPI Backend Docker Build and Run Script

set -e  # Exit on any error

echo "Building FastAPI Backend Docker Image..."

# Build the Docker image
docker build -f backend/Dockerfile.fastapi -t todo-fastapi-backend ..

echo "Build completed successfully!"

echo "To run the container, use:"
echo "docker run -p 8000:8000 -e DATABASE_URL='sqlite:///./todo_app.db' todo-fastapi-backend"

echo ""
echo "To run with docker-compose (recommended):"
echo "cd backend && docker-compose up -d"