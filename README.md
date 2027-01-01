# Wisecow DevOps Project - Keerthi Biradar

Wisecow containerised, Kubernetes manifests, TLS ingress, GitHub Actions.

The original Wisecow application source is [nyrahul/wisecow](https://github.com/nyrahul/wisecow); this repository packages and deploys it with DevOps tooling.

## How it works

- The Dockerfile packs the app into a container image.
- Kubernetes runs 2 copies of the app (see `k8s/deployment.yaml`).
- The Service provides access to the pods.
- The Ingress provides TLS HTTPS access.
- GitHub Actions builds the image on push.

## Scripts

Chosen scripts 1 and 3, plus an extra application health check:

1. `scripts/health.sh` - system health check: reports CPU, memory and disk usage, with 80% thresholds (configurable) and alerts written to an alert log (`alerts.log`).
3. `scripts/log_analyser.py` - log analyser: counts ERROR/WARN/INFO entries and 404 responses, and lists the most requested pages and most frequent IP addresses.
- Extra: `scripts/app_health.py` - application health check: makes an HTTP request to the app (default `http://localhost:8080/`), reports the HTTP status and whether the app is up or down, exiting non-zero when down.

## Project structure

- `app.py` - Wisecow web app
- `Dockerfile` - container image definition
- `k8s/deployment.yaml` - Deployment, Service and Ingress
- `scripts/health.sh` - system health check with thresholds and alert logging
- `scripts/log_analyser.py` - log analyser (levels, 404s, top pages, top IPs)
- `scripts/app_health.py` - HTTP up/down application health check
- `.github/workflows/build.yml` - GitHub Actions build workflow
