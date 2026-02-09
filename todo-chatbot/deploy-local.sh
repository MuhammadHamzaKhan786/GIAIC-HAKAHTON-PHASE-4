#!/bin/bash
# Local deployment script for Todo Chatbot on Minikube

set -e  # Exit on any error

echo "🚀 Starting local deployment of Todo Chatbot on Minikube..."

# Check if minikube is running
if ! minikube status &> /dev/null; then
    echo "❌ Minikube is not running. Please start minikube first:"
    echo "   minikube start"
    exit 1
fi

echo "✅ Minikube is running"

# Build Docker images
echo "🐳 Building Docker images..."
docker build -t todo-frontend:latest ../frontend
docker build -t todo-backend:latest ../backend

# Load images into minikube
echo "📦 Loading images into minikube..."
minikube image load todo-frontend:latest
minikube image load todo-backend:latest

# Remove existing deployment if it exists
echo "🧹 Cleaning up existing deployment..."
helm uninstall todo-chatbot 2>/dev/null || true

# Deploy the application
echo "🚀 Deploying application..."
helm install todo-chatbot . -f values-local-minikube.yaml

echo "⏳ Waiting for deployments to be ready..."
kubectl wait --for=condition=ready pod -l app=frontend --timeout=180s
kubectl wait --for=condition=ready pod -l app=backend --timeout=180s

echo ""
echo "🎉 Deployment completed successfully!"
echo ""
echo "📱 Access the application:"
echo "   Frontend: http://$(minikube ip):30080"
echo "   Backend:  http://$(minikube ip):30081"
echo ""
echo "📝 Or use port forwarding for local access:"
echo "   kubectl port-forward svc/todo-chatbot-frontend 3000:3000"
echo "   kubectl port-forward svc/todo-chatbot-backend 8000:8000"
echo ""
echo "🔍 Check status with:"
echo "   kubectl get pods"
echo "   kubectl get svc"
echo "   kubectl logs -l app=frontend"
echo "   kubectl logs -l app=backend"