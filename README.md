# GitHub Actions ONLY Demo

A showcase repo that uses **only GitHub Actions** (no external cloud) to demonstrate:
- ✅ CI: matrix testing (Python 3.10, 3.11) with caching and build artifacts
- 🐳 Container: build and publish a Docker image to **GitHub Container Registry (GHCR)** using `GITHUB_TOKEN`
- 🌐 Pages: deploy a static site from `/site` to **GitHub Pages**

## Structure
```
app.py                # tiny Flask app (for build/test only)
tests/test_app.py     # a sample unit test
Dockerfile            # container image for GHCR
site/index.html       # static site deployed to Pages
.github/workflows/
  ci.yml              # CI pipeline (matrix + cache + artifacts)
  docker-publish.yml  # Build & push image to GHCR
  pages.yml           # Deploy static site to GitHub Pages
```

## Local run (optional)
```bash
pip install -r requirements.txt -r requirements-dev.txt
pytest -q
docker build -t gh-actions-only-demo .
docker run -p 5000:5000 gh-actions-only-demo
```

## How to use
1. Create a new GitHub repo and push these files to `main`.
2. For GHCR publishing, ensure the repo has **Packages: write** permission in workflow (already set).
   - Image will publish to: `ghcr.io/<OWNER>/<REPO>:latest`
3. For GitHub Pages:
   - In repo settings → Pages → set "Build and deployment" = "GitHub Actions".
   - The workflow `pages.yml` uploads `/site` and deploys.

No external secrets required.
