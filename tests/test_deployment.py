from __future__ import annotations

import sqlite3
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANAGE = ROOT / "scripts" / "manage_database.py"


def run_manage(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(MANAGE), *args],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )


def test_deployment_static_qualification():
    result = subprocess.run(
        [sys.executable, "scripts/qualify_deployment.py"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_database_migrate_backup_and_restore_are_atomic(tmp_path):
    database = tmp_path / "synoptic.db"
    backup = tmp_path / "backup.db"
    restored = tmp_path / "restored.db"

    migrated = run_manage("migrate", str(database))
    assert migrated.returncode == 0, migrated.stdout + migrated.stderr
    with sqlite3.connect(database) as connection:
        connection.execute("CREATE TABLE deployment_probe(value TEXT NOT NULL)")
        connection.execute("INSERT INTO deployment_probe(value) VALUES ('preserved')")
        connection.commit()

    copied = run_manage("backup", str(database), str(backup))
    assert copied.returncode == 0, copied.stdout + copied.stderr
    refused = run_manage("restore", str(backup), str(database))
    assert refused.returncode != 0
    restored_result = run_manage("restore", str(backup), str(restored))
    assert restored_result.returncode == 0, restored_result.stdout + restored_result.stderr
    with sqlite3.connect(restored) as connection:
        assert connection.execute("SELECT value FROM deployment_probe").fetchone() == ("preserved",)
