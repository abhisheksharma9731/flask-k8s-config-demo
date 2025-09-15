# Flask K8s Config Demo 🚀

A demo project showing how to run a **Flask application with Kubernetes ConfigMaps and Secrets**.


## 🐳 DockerHub
Images are automatically built and pushed to:  
👉 [DockerHub: abhisheksharma9731/flask-k8s-config-demo](https://hub.docker.com/r/abhisheksharma9731/flask-k8s-config-demo)

## ⚙️ GitHub Actions
This repository uses GitHub Actions to:  
- Build the Docker image  
- Push it to DockerHub on each `main` branch push  

![Build Status](https://github.com/abhisheksharma9731/flask-k8s-config-demo/actions/workflows/docker-build.yml/badge.svg)

## 🚀 How to Deploy on Kubernetes
```bash
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secret.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml


---

## 🖥️ 3. Commands to Commit & Push

Make sure you’re inside your project folder (`flask-k8s-config-demo/`):

```bash
# Ensure workflow folder exists
mkdir -p .github/workflows

# Save workflow file
nano .github/workflows/docker-build.yml
# (paste YAML above, save + exit)

# Save README
nano README.md
# (paste Markdown above, save + exit)

# Add files to Git
git add .github/workflows/docker-build.yml README.md

# Commit changes
git commit -m "Add GitHub Actions workflow and README for flask-k8s-config-demo"

# Push to GitHub
git push origin main

