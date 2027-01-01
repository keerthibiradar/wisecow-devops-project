# AccuKnox DevOps Trainee Project - Keerthi Biradar

Wisecow containerised, Kubernetes manifests, TLS ingress, GitHub Actions. Scripts: system health, log analyser.

## How it works

- The Dockerfile packs the app into a container image.
- Kubernetes runs 2 copies of the app (see `k8s/deployment.yaml`).
- The Service provides access to the pods.
- The Ingress provides TLS HTTPS access.
- GitHub Actions builds the image on push.

## Project structure

- `app.py` - Wisecow web app
- `Dockerfile` - container image definition
- `k8s/deployment.yaml` - Deployment, Service and Ingress
- `scripts/health.sh` - system health check
- `scripts/log_analyser.py` - log analyser
- `.github/workflows/build.yml` - GitHub Actions build workflow
