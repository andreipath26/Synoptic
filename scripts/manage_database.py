#!/usr/bin/env python3
"""Deterministic SQLite migration, backup, and restore operations."""

from __future__ import annotations

import argparse
import os
import shutil
import sqlite3
import tempfile
from pathlib import Path

from app.db import init_db


def _integrity_check(path: Path) -> None:
    with sqlite3.connect(path) as connection:
        result = connection.execute("PRAGMA integrity_check").fetchone()
    if not result or result[0] != "ok":
        raise SystemExit(f"SQLite integrity check failed for {path}: {result!r}")


def migrate(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    previous = os.environ.get("SYNOPTIC_DATABASE")
    os.environ["SYNOPTIC_DATABASE"] = str(path)
    try:
        init_db()
    finally:
        if previous is None:
            os.environ.pop("SYNOPTIC_DATABASE", None)
        else:
            os.environ["SYNOPTIC_DATABASE"] = previous
    _integrity_check(path)
    print(f"Migrated and verified {path}")


def backup(source: Path, destination: Path) -> None:
    if not source.is_file():
        raise SystemExit(f"Database does not exist: {source}")
    _integrity_check(source)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(prefix=f".{destination.name}.", dir=destination.parent, delete=False) as handle:
        temporary = Path(handle.name)
    try:
        with sqlite3.connect(source) as source_db, sqlite3.connect(temporary) as target_db:
            source_db.backup(target_db)
        _integrity_check(temporary)
        os.replace(temporary, destination)
    finally:
        temporary.unlink(missing_ok=True)
    print(f"Backed up {source} to {destination}")


def restore(source: Path, destination: Path, *, force: bool) -> None:
    if not source.is_file():
        raise SystemExit(f"Backup does not exist: {source}")
    if destination.exists() and not force:
        raise SystemExit(f"Refusing to overwrite {destination}; pass --force")
    _integrity_check(source)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(prefix=f".{destination.name}.", dir=destination.parent, delete=False) as handle:
        temporary = Path(handle.name)
    try:
        shutil.copyfile(source, temporary)
        _integrity_check(temporary)
        os.replace(temporary, destination)
    finally:
        temporary.unlink(missing_ok=True)
    print(f"Restored {source} to {destination}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    migrate_parser = subparsers.add_parser("migrate")
    migrate_parser.add_argument("database", type=Path)
    backup_parser = subparsers.add_parser("backup")
    backup_parser.add_argument("source", type=Path)
    backup_parser.add_argument("destination", type=Path)
    restore_parser = subparsers.add_parser("restore")
    restore_parser.add_argument("source", type=Path)
    restore_parser.add_argument("destination", type=Path)
    restore_parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    if args.command == "migrate":
        migrate(args.database)
    elif args.command == "backup":
        backup(args.source, args.destination)
    else:
        restore(args.source, args.destination, force=args.force)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
