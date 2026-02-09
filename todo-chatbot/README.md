# Todo Chatbot Helm Chart

This Helm chart deploys the Todo Chatbot application, which consists of a Next.js frontend and a FastAPI backend.

## Prerequisites

- Kubernetes cluster (tested with Minikube)
- Helm 3+
- Docker images for frontend and backend built and available

## Quick Start

### For Local Development with Minikube

1. Start Minikube:
```bash
minikube start
```

2. Build your Docker images and load them into Minikube:
```bash
# Build frontend image
docker build -t todo-frontend:latest ./frontend
# Build backend image
docker build -t todo-backend:latest ./backend

# Load images into minikube
minikube image load todo-frontend:latest
minikube image load todo-backend:latest
```

3. Deploy using the local values:
```bash
helm install todo-chatbot ./todo-chatbot -f values-local-minikube.yaml
```

### Access the Application

After deployment, you can access the application:

- Frontend: `http://$(minikube ip):30080`
- Backend: `http://$(minikube ip):30081`

Or use port forwarding:
```bash
kubectl port-forward svc/todo-chatbot-frontend 3000:3000
kubectl port-forward svc/todo-chatbot-backend 8000:8000
```

## Configuration

The following tables lists the configurable parameters of the todo-chatbot chart and their default values.

### Frontend Parameters

| Parameter                          | Description                                      | Default                   |
|------------------------------------|--------------------------------------------------|---------------------------|
| `frontend.replicaCount`           | Number of frontend replicas                      | `1`                       |
| `frontend.image.repository`       | Frontend image repository                        | `todo-frontend`           |
| `frontend.image.pullPolicy`       | Frontend image pull policy                       | `IfNotPresent`            |
| `frontend.image.tag`              | Frontend image tag                               | `""` (defaults to appVersion) |
| `frontend.service.type`           | Frontend service type                            | `NodePort`                |
| `frontend.service.port`           | Frontend service port                            | `3000`                    |
| `frontend.service.nodePort`       | Frontend NodePort (if service type is NodePort)  | `30080`                   |

### Backend Parameters

| Parameter                          | Description                                      | Default                   |
|------------------------------------|--------------------------------------------------|---------------------------|
| `backend.replicaCount`            | Number of backend replicas                       | `1`                       |
| `backend.image.repository`        | Backend image repository                         | `todo-backend`            |
| `backend.image.pullPolicy`        | Backend image pull policy                        | `IfNotPresent`            |
| `backend.image.tag`               | Backend image tag                                | `""` (defaults to appVersion) |
| `backend.service.type`            | Backend service type                             | `NodePort`                |
| `backend.service.port`            | Backend service port                             | `8000`                    |
| `backend.service.nodePort`        | Backend NodePort (if service type is NodePort)   | `30081`                   |
| `backend.env.DATABASE_URL`        | Database connection string                       | `"postgresql://..."`      |
| `backend.env.JWT_SECRET`          | JWT secret for authentication                    | `"local-dev-jwt-secret..."` |
| `backend.env.BETTER_AUTH_SECRET`  | Better Auth secret                               | `"local-better-auth-sec..."` |
| `backend.env.OPENAI_API_KEY`      | OpenAI API key                                   | `""`                      |

### Database Parameters (Optional)

| Parameter                                       | Description                                 | Default  |
|-------------------------------------------------|---------------------------------------------|----------|
| `database.enabled`                              | Enable local PostgreSQL deployment          | `false`  |
| `database.postgresql.auth.username`            | PostgreSQL username                         | `"todo_user"` |
| `database.postgresql.auth.password`            | PostgreSQL password                         | `"todo_password"` |
| `database.postgresql.auth.database`            | PostgreSQL database name                    | `"todo_db"` |

## Values Files

- `values.yaml`: Default values for production
- `values-local.yaml`: Local development values
- `values-local-minikube.yaml`: Optimized values for Minikube local development

## Troubleshooting

### Common Issues

1. **Images not found**: Make sure to load your Docker images into Minikube:
   ```bash
   minikube image load todo-frontend:latest
   minikube image load todo-backend:latest
   ```

2. **Accessing services**: If using NodePort services, access via:
   ```bash
   minikube service todo-chatbot-frontend --url
   minikube service todo-chatbot-backend --url
   ```

3. **Viewing logs**:
   ```bash
   kubectl logs -l app=frontend
   kubectl logs -l app=backend
   ```

### Useful Commands

- Check deployment status: `kubectl get pods`
- Check services: `kubectl get svc`
- Check logs: `kubectl logs -l app=frontend` or `kubectl logs -l app=backend`
- Port forward for local access: `kubectl port-forward svc/todo-chatbot-frontend 3000:3000`

## Uninstall

To uninstall the chart:
```bash
helm uninstall todo-chatbot
```