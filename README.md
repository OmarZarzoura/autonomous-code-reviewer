# Autonomous Code Reviewer & Refactorer

Company-ready service that performs static analysis, formatting, and AI-style suggestions on pull requests.

## Features
- Static analysis: Ruff/Flake8 rules + Bandit security checks
- Auto-formatting with Black
- Simple "LLM-like" heuristic suggestions (templates)
- Webhook receiver (GitHub App style) + CLI for local repos
- REST API (FastAPI) + HTML report export
- Docker + CI + tests

## Quick Start
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
# analyze a repo path locally
python tools/review_cli.py --path ./sample_repo
```

## Docker
```bash
docker build -t code-reviewer .
docker run -p 8000:8000 code-reviewer
```
