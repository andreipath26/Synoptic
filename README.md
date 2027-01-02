# Synoptic

Synoptic is a free-first, user-configurable platform for collecting, preserving, searching, and investigating information from multiple sources.

It is a deterministic evidence and research workspace. The current release does not require inference: it stores source material, records provenance, extracts bounded structure, supports repeatable search and analysis, and keeps failures visible. Forecasting, generative summaries, and other model-assisted features remain roadmap work and are never presented as current capabilities.

## Download and install

Synoptic is currently distributed from the GitHub repository rather than from a public binary-release catalogue. The supported installation paths are source installation, Docker Compose, and a locally built Debian package.

### Requirements

For source installation:

- Python 3.11 or newer;
- `pip` and `venv`;
- Git;
- Node.js and npm only when developing or rebuilding the frontend.

For Docker, install Docker Engine with the Compose plugin. For the Debian package, use a Debian/Ubuntu system with `dpkg`, `desktop-file-utils`, and Python 3.

### Option 1: install from GitHub and run the application

```bash
git clone https://github.com/andreipath26/Synoptic.git
cd Synoptic

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.lock
python -m pip install --no-deps .

npm --prefix frontend ci
npm --prefix frontend run build

uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000` in a browser. Verify that the server is ready with:

```bash
curl http://127.0.0.1:8000/health
```

The API documentation is available at `http://127.0.0.1:8000/docs`. Stop the server with `Ctrl-C`.

The compiled frontend is served by the same FastAPI process. If you intentionally skip the frontend build, the API remains available at `/docs` and `/health`, but `/` will return `404` because no dashboard files exist yet.

The default database is created in the current working directory. To place it elsewhere, set `SYNOPTIC_DATABASE` before starting Synoptic:

```bash
export SYNOPTIC_DATABASE="$PWD/data/synoptic.db"
mkdir -p data
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

The application may perform its configured initial collection and scheduler work at startup. To run it without automatic ingestion or scheduling during local development:

```bash
SYNOPTIC_AUTO_INGEST=0 SYNOPTIC_SCHEDULER_ENABLED=0 \
  uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### Option 2: run with Docker Compose

```bash
git clone https://github.com/andreipath26/Synoptic.git
cd Synoptic
docker compose up --build
```

Then open `http://127.0.0.1:8000`. Compose persists the database in the `synoptic-data` volume and binds the service to loopback. Stop it with `Ctrl-C`; remove the container while retaining the data volume with `docker compose down`, or remove the data as well with `docker compose down -v`.

### Option 3: build and install a Debian package

From a cloned repository on Debian or Ubuntu:

```bash
sudo apt-get update
sudo apt-get install -y python3 python3-venv npm desktop-file-utils dpkg-dev
./packaging/deb/build-deb.sh
sudo apt install ./synoptic_0.2.0_$(dpkg --print-architecture).deb
synoptic
```

The package builder creates the Debian file in the repository root. The installed `synoptic` launcher starts the local server and opens the dashboard in the available browser. It stores user data under `${XDG_DATA_HOME:-$HOME/.local/share}/synoptic` and logs under `${XDG_STATE_HOME:-$HOME/.local/state}/synoptic`.

The package is architecture-specific and must be built on, or for, the target architecture. The package builder installs the locked Python dependencies and builds the frontend, so the first package build requires network access.

### Frontend development

The normal source installation serves the backend/API. To work on the Preact dashboard separately, keep the backend running in one terminal and run:

```bash
npm --prefix frontend ci
npm --prefix frontend run dev
```

Use the Vite URL printed by npm; its `/api` requests are proxied to the local backend on port 8000. Build the production frontend with `npm --prefix frontend run build`.

## What is implemented

### Collection and source management

The current backend supports configured ingestion for RSS, Atom, GDELT, Google News, USGS, GDACS, ReliefWeb, weather, NASA FIRMS, JSON, CSV, XML, CAP, sitemaps, text/Markdown, and local files. It also contains bounded extraction paths for PDF, DOCX, ODT, XLSX, PPTX, HTML, JSON, images/OCR where the optional dependency is installed, and bounded archives. Audio/video metadata and available captions can be retained without pretending that unavailable media was analysed.

Every source has an explicit connector contract, validation, retry/error state, raw-content hash, provenance, source history, and freshness/staleness information. Failed or incomplete collection is recorded rather than silently substituted with another source.

### Evidence and analysis

Collected material is stored as evidence fragments with source, timestamp, locator, and transformation metadata. The platform exposes claims, annotations, evidence links, source stances, deterministic search, filtering, clustering, entities, timelines, and research packets.

Location-aware records can preserve coordinates and source-backed route context. Synoptic does not currently claim to calculate a safe, navigable route from unverified reporting; routing and field-operations analysis remain bounded roadmap work.

### Dashboard and voice mode

The frontend is a Preact/Vite dashboard with workspace, source, evidence, activity, analysis, research, settings, and status views. Source history and freshness are visible, and analysis failures are surfaced in the workspace instead of disappearing.

Voice mode is a command interface, not automatic execution. Speech is converted into a preview, the user must explicitly confirm it, and the command is then checked against the workspace and action allowlist. Confirmation sessions are short-lived and single-use; confirm/cancel/expiry/rejection are audited. Audio is not stored by Synoptic.

## Deterministic boundary

Synoptic is designed to work without an LLM, embeddings, or paid APIs. The present release does not make probabilistic forecasts or silently infer facts. Optional models may later assist with bounded extraction, translation, summarisation, anomaly review, or forecasting, but each model-derived result must remain labelled, reproducible where possible, and linked to its underlying evidence.

## Architecture

- `app/` — FastAPI application, database layer, schemas, ingestion, evidence, search, commands, and API routes.
- `frontend/` — Preact/Vite dashboard and browser qualification harness.
- `tests/` — backend, connector, voice, deployment, and integration tests.
- `scripts/` — database migration/backup/restore, qualification, packaging, and archive-manifest tooling.
- `packaging/` — Debian packaging and container entrypoint.
- `ROADMAP.md` — the authoritative product and implementation roadmap.
- `PLATFORM_IMPLEMENTATION_LEDGER.md` — the execution ledger and current verification evidence.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.lock
python -m pip install --no-deps -e .
uvicorn app.main:app --reload
```

The API is then available at `http://127.0.0.1:8000`.

- OpenAPI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
- Health: `http://127.0.0.1:8000/health`

For the frontend:

```bash
npm --prefix frontend ci
npm --prefix frontend run dev
```

## Docker Compose

```bash
docker compose up --build
```

The compose service binds to loopback by default, runs as the non-root `synoptic` user, uses a persistent data volume, has a healthcheck, and runs migrations through `packaging/container/entrypoint.sh` before serving. Review the compose and environment files before exposing the service beyond the local machine.

## Database operations

```bash
python scripts/manage_database.py migrate
python scripts/manage_database.py backup --output backups/synoptic.sqlite3
python scripts/manage_database.py restore --input backups/synoptic.sqlite3
```

Backup and restore perform integrity checks and use an atomic replacement path. Do not restore over a live database without first stopping the service and retaining a backup.

## Debian package

```bash
./packaging/deb/build-deb.sh
sudo apt install ./synoptic_0.2.0_$(dpkg --print-architecture).deb
```

The package is architecture-specific, carries the shared application version (`0.2.0` in the current tree), uses reproducible build controls where supported, and protects service start-up with PID/start-time checks. Package qualification is part of CI; a package is not considered deployable merely because it builds.

## REST examples

Create a workspace:

```bash
curl -X POST http://127.0.0.1:8000/api/workspaces \
  -H 'content-type: application/json' \
  -d '{"name":"Oil monitoring","description":"Evidence workspace"}'
```

Add and ingest an RSS source:

```bash
curl -X POST http://127.0.0.1:8000/api/workspaces/1/sources \
  -H 'content-type: application/json' \
  -d '{"name":"Example feed","kind":"rss","config":{"url":"https://example.com/feed.xml"}}'

curl -X POST http://127.0.0.1:8000/api/workspaces/1/ingest
```

Search and inspect freshness/history:

```bash
curl 'http://127.0.0.1:8000/api/workspaces/1/search?q=shipping'
curl http://127.0.0.1:8000/api/workspaces/1/sources/1/staleness
curl http://127.0.0.1:8000/api/workspaces/1/sources/1/history
```

The OpenAPI document is the authoritative API reference.

## Verification

The repository qualification pipeline covers backend tests and coverage, frontend build/tests, browser and accessibility checks, PWA checks, deployment qualification, migrations, backup/restore, Debian packaging, Docker smoke tests, and archive-manifest validation.

The latest verified main-branch workflow completed all stages successfully (run 215). The current backend suite contains 134 passing tests. These results describe the tested implementation; they do not close every roadmap gate.

## Status and roadmap

Phase 0 remains the active phase. Phase 1 is locked until the Phase 0 exit criteria in `ROADMAP.md` are satisfied. The roadmap and ledger are the source of truth; older planning documents and README claims must not override them.

The remaining product work includes, among other items, broader discovery and connector coverage, multilingual and media workflows, richer offline/synchronisation behavior, live streaming, research/report workflows, MCP and CLI/Python interfaces, collaboration and access controls, secure submissions, geospatial/field workflows, and clearly labelled model-assisted forecasting. Those items are not represented as finished here.

## Principles

- Evidence before conclusions.
- Provenance and failures are first-class data.
- Deterministic operation without mandatory inference.
- Paid providers are optional, not hidden dependencies.
- User confirmation before voice-triggered actions.
- No phase advancement until its exit criteria are actually verified.

## Supporting documentation

- [Authoritative roadmap](ROADMAP.md)
- [Implementation ledger](PLATFORM_IMPLEMENTATION_LEDGER.md)
- [Product and platform architecture](docs/)
- [Deployment qualification](scripts/qualify_deployment.py)
- [Frontend browser qualification](frontend/browser-qualification.mjs)
