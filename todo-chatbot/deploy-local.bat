@echo off
REM Local deployment script for Todo Chatbot on Minikube for Windows

echo 🚀 Starting local deployment of Todo Chatbot on Minikube...

REM Check if minikube is running
minikube status >nul 2>&1
if errorlevel 1 (
    echo ❌ Minikube is not running. Please start minikube first:
    echo    minikube start
    exit /b 1
)

echo ✅ Minikube is running

REM Build Docker images
echo 🐳 Building Docker images...
docker build -t todo-frontend:latest ..\frontend
docker build -t todo-backend:latest ..\backend

REM Load images into minikube
echo 📦 Loading images into minikube...
minikube image load todo-frontend:latest
minikube image load todo-backend:latest

REM Remove existing deployment if it exists
echo 🧹 Cleaning up existing deployment...
helm uninstall todo-chatbot 2>nul || echo Deployment not found, continuing...

REM Deploy the application
echo 🚀 Deploying application...
helm install todo-chatbot . -f values-local-minikube.yaml

echo ⏳ Waiting for deployments to be ready...
kubectl wait --for=condition=ready pod -l app=frontend --timeout=180s
kubectl wait --for=condition=ready pod -l app=backend --timeout=180s

echo.
echo 🎉 Deployment completed successfully!
echo.
echo 📱 Access the application:
echo    Find NodePort addresses:
kubectl get svc
echo.
echo 🔍 Check status with:
echo    kubectl get pods
echo    kubectl get svc
echo    kubectl logs -l app=frontend
echo    kubectl logs -l app=backend