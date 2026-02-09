# FastAPI Backend Docker Setup

This document explains how to build and run the FastAPI backend using Docker.

## Prerequisites

- Docker installed on your system
- Docker Compose (optional but recommended)
- `.env` file with required environment variables

## Building the Docker Image

### Option 1: Build Directly

```bash
# Build the image
docker build -f backend/Dockerfile.fastapi -t todo-fastapi-backend .

# Run the container
docker run -p 8000:8000 -e DATABASE_URL='sqlite:///./todo_app.db' todo-fastapi-backend
```

### Option 2: Using the Build Script

```bash
# Make the script executable (Linux/Mac)
chmod +x build_backend_docker.sh

# Run the build script
./build_backend_docker.sh
```

For Windows, use:
```cmd
build_backend_docker.bat
```

## Running with Docker Compose

The recommended way to run the backend with all dependencies is using Docker Compose:

```bash
# From the backend directory
cd backend
docker-compose up -d
```

Or from the root directory:
```bash
docker-compose -f docker-compose.backend.yml up -d
```

## Environment Variables

The backend expects the following environment variables:

- `DATABASE_URL`: Database connection string (defaults to SQLite if not set)
- `OPENAI_API_KEY`: Your OpenAI API key for AI functionality
- `SECRET_KEY`: Secret key for JWT token signing

Make sure to set these in your `.env` file or as environment variables.

## Ports

- The backend runs on port 8000 inside the container
- Map it to any host port (commonly 8000)

## Volumes (Development)

For development, the compose file mounts the backend directory to enable live reloading. Remove the volume mount for production deployments.

## Services

The Docker Compose configuration includes:

- **backend**: The FastAPI application
- **db**: PostgreSQL database (when using backend/docker-compose.yml)

## Health Check

The Docker image includes a health check that verifies the `/health` endpoint is responding.

## Troubleshooting

1. **Database Connection Issues**: Ensure your DATABASE_URL is properly formatted and accessible
2. **Missing Dependencies**: Check that all required packages are in requirements.txt
3. **Port Already in Use**: Change the host port mapping in docker-compose file
4. **Environment Variables**: Verify that all required environment variables are set