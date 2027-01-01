# Synoptic laptop test build

This is the current source-run test version. It requires Python 3.11+ and Node.js/npm for the frontend build. No paid API keys are required for the default workspace.

## Linux/macOS

```bash
git clone https://github.com/andreipath26/Synoptic.git
cd Synoptic
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[test]"
cd frontend
npm ci
npm run build
cd ..
SYNOPTIC_AUTO_INGEST=1 SYNOPTIC_SCHEDULER_ENABLED=1 uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/` for the dashboard and `http://127.0.0.1:8000/docs` for the API.

## Windows PowerShell

```powershell
git clone https://github.com/andreipath26/Synoptic.git
cd Synoptic
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
cd frontend
npm ci
npm run build
cd ..
$env:SYNOPTIC_AUTO_INGEST = "1"
$env:SYNOPTIC_SCHEDULER_ENABLED = "1"
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## Verify before testing

```bash
pytest
```

The application stores its SQLite database in `synoptic.db` by default. To keep it elsewhere, set `SYNOPTIC_DATABASE` to an explicit path.

This is a development/test build, not yet a signed desktop installer. The default World Now workspace includes free public sources and records source failures individually; paid providers are not required.
