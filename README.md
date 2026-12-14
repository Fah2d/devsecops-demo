# DevSecOps CI/CD Demo

A small Python web app with a GitHub Actions pipeline that tests it, scans it for security problems, and ships it as a Docker image. Nothing ships unless every check passes.

## The pipeline

```
push code ──► Lint & Test ─────────┐
          └─► Security Scan ───────┴─► Build & Push Docker Image (ghcr.io)
```

| Job | What it does | Fails when |
|---|---|---|
| Lint & Test | Checks code style (ruff) and runs unit tests (pytest) | Code is sloppy or a test breaks |
| Dependency Security Scan | Checks every library against known-vulnerability databases (pip-audit) | A dependency has a known security hole |
| Build & Push | Packages the app as a Docker image and stores it in GitHub's registry | Only runs if both jobs above pass |

Also on: **Dependabot** (auto-PRs for outdated dependencies) and **CodeQL** (scans our own code for security bugs).

## Files

| File | Purpose |
|---|---|
| `app.py` | The app (2 web pages + an `add` function) |
| `tests/test_app.py` | Unit tests |
| `requirements.txt` | App dependencies |
| `requirements-dev.txt` | Tools used only by the pipeline |
| `Dockerfile` | Recipe for packaging the app into a container |
| `.github/workflows/ci.yml` | **The pipeline** |
| `.github/dependabot.yml` | Dependabot settings |

## Run it locally (optional)

```bash
pip install -r requirements.txt -r requirements-dev.txt
pytest -v
python app.py          # open http://localhost:8000
```

With Docker:

```bash
docker build -t demo .
docker run -p 8000:8000 demo
```

## Demo script (about 10 minutes)

1. **Explain** (1 min): DevOps automates the path from code to production; this pipeline is a small version of what we'll build for Diriyah.
2. **Show the green run** (2 min): Actions tab → latest run → the 3 jobs, and that Build waits for Test and Security.
3. **Break a test** (2 min): in `app.py` change `return a + b` to `return a - b`, push. Lint & Test turns red and Build is skipped.
4. **Break security** (2 min): revert step 3, add `requests==2.19.0` to `requirements.txt`, push. The security scan turns red, lists the vulnerabilities, and Build is skipped.
5. **Fix it** (1 min): remove the line, push. Everything goes green and the image shows under Packages.
6. **Map it to our stack** (2 min): GitHub Actions = same; pip-audit/CodeQL ≈ GitHub Advanced Security; GHCR ≈ JFrog Artifactory; next steps are Argo CD deploying the image to Kubernetes and Tosca for functional tests.
