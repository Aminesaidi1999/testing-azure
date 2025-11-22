#!/bin/bash

# =============================================
# Product Price Prediction API - Command Guide
# =============================================

# --------------------------
# 1. Local Setup Commands
# --------------------------

# Clone repository (if needed)
git clone https://github.com/your-username/product-price-prediction.git
cd product-price-prediction

# Create virtual environment
python -m venv venv

# Activate environment (Linux/Mac)
source venv/bin/activate

# Activate environment (Windows)
# venv\Scripts\activate

# Install dependencies
pip install fastapi uvicorn pandas scikit-learn joblib python-multipart

# Run FastAPI locally
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Test API with curl
curl -X POST "http://localhost:8000/predict" \
-H "Content-Type: application/json" \
-d '{
    "Index": 1,
    "Name": "Premium Headphones",
    "Description": "Noise cancelling wireless headphones",
    "Brand": "AudioTech",
    "Category": "Electronics",
    "Price": 0,
    "Currency": "USD",
    "Stock": 50,
    "EAN": 1234567890123,
    "Color": "Black",
    "Size": "Medium",
    "Availability": "In Stock",
    "Internal_ID": 1001
}'

# --------------------------
# 2. Docker Commands
# --------------------------

# Build Docker image
docker build -t product-price-api .

# Run Docker container
docker run -d -p 8000:8000 --name price-prediction-container product-price-api

# Stop Docker container
docker stop price-prediction-container

# Remove Docker container
docker rm price-prediction-container

# Remove Docker image
docker rmi product-price-api

# --------------------------
# 3. Azure Deployment Commands
# --------------------------

# Login to Azure
az login

# Create resource group
az group create --name price-prediction-group --location eastus

# Create Azure Container Registry
az acr create --resource-group price-prediction-group --name pricepredregistry --sku Basic

# Login to ACR
az acr login --name pricepredregistry

# Tag Docker image
docker tag product-price-api pricepredregistry.azurecr.io/product-price-api:latest

# Push image to ACR
docker push pricepredregistry.azurecr.io/product-price-api:latest

# Create container instance
az container create \
--resource-group price-prediction-group \
--name price-prediction-container \
--image pricepredregistry.azurecr.io/product-price-api:latest \
--cpu 1 --memory 1 --ports 8000 \
--ip-address Public --location eastus

# View container logs
az container logs --resource-group price-prediction-group --name price-prediction-container

# Restart container
az container restart --resource-group price-prediction-group --name price-prediction-container

# Delete container
az container delete --resource-group price-prediction-group --name price-prediction-container

# --------------------------
# 4. Model Management Commands
# --------------------------

# Force retraining (delete existing model)
rm -f model.pkl

# Generate requirements.txt
pip freeze > requirements.txt

# --------------------------
# 5. Utility Commands
# --------------------------

# Check Python version
python --version

# Check pip version
pip --version

# Check Docker version
docker --version

# Check Azure CLI version
az --version

# List all Docker containers
docker ps -a

# List all Docker images
docker images

# Remove all stopped containers
docker container prune

# Remove all unused images
docker image prune -a
