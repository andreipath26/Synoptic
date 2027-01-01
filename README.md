# Synoptic

**See what matters.**

Synoptic is a free-first, user-configurable monitoring and intelligence workspace. Users define what they want to follow—any topic, project, organisation, place, technology, market, or research question—and combine free public sources with optional providers of their choice.

## Current foundation

The first working vertical slice includes:

- FastAPI backend
- SQLite persistence
- workspace creation and listing
- RSS/Atom source registration
- feed ingestion
- topic matching
- deterministic deduplication
- evidence-linked item records
- Docker and Docker Compose deployment
- initial API tests

The product is designed to work without paid data services or mandatory API keys.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[test]"
uvicorn app.main:app --reload
```

Open the API documentation at http://127.0.0.1:8000/docs.

Run tests:

```bash
pytest
```

## Run with Docker

```bash
docker compose up --build
```

The SQLite database is stored in the `synoptic-data` Docker volume.

## Direction

Synoptic is not a fixed conflict-news dashboard. It is a customisable information workspace with free-first ingestion, optional bring-your-own API keys, source evidence, configurable dashboards, alerts, exports, local operation, and headless-server deployment.

See [BRAINSTORMING.md](BRAINSTORMING.md) for the complete product concept and roadmap.
