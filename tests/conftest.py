"""Shared test isolation and deterministic runtime settings for the Phase 0 suite."""
import pytest


@pytest.fixture(autouse=True)
def isolated_runtime(tmp_path, monkeypatch):
    """Give every test a fresh database and import directory.

    The application resolves its database path through app.db.DATABASE_PATH,
    so patching that module value also covers modules imported before the
    fixture runs.
    """
    from app import db

    database = tmp_path / "synoptic.sqlite3"
    import_dir = tmp_path / "imports"
    monkeypatch.setattr(db, "DATABASE_PATH", database)
    monkeypatch.setenv("SYNOPTIC_DATABASE", str(database))
    monkeypatch.setenv("SYNOPTIC_IMPORT_DIR", str(import_dir))
    monkeypatch.setenv("SYNOPTIC_AUTO_INGEST", "0")
    monkeypatch.setenv("SYNOPTIC_SCHEDULER_ENABLED", "0")
    yield
