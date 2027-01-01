import os
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(os.getenv("SYNOPTIC_DATABASE", "synoptic.db"))


def connect() -> sqlite3.Connection:
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db() -> None:
    with connect() as db:
        db.executescript(
            """
            CREATE TABLE IF NOT EXISTS workspaces (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                topics TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS sources (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                name TEXT NOT NULL,
                url TEXT NOT NULL,
                kind TEXT NOT NULL DEFAULT 'rss',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                last_checked_at TEXT,
                last_success_at TEXT,
                last_error TEXT,
                consecutive_failures INTEGER NOT NULL DEFAULT 0,
                etag TEXT,
                last_modified TEXT,
                next_attempt_at TEXT,
                UNIQUE(workspace_id, url)
            );

            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                source_id INTEGER NOT NULL REFERENCES sources(id) ON DELETE CASCADE,
                title TEXT NOT NULL,
                url TEXT NOT NULL,
                summary TEXT NOT NULL DEFAULT '',
                published_at TEXT,
                content_hash TEXT NOT NULL,
                matched_topics TEXT NOT NULL DEFAULT '',
                collected_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(workspace_id, content_hash)
            );

            CREATE TABLE IF NOT EXISTS ingestion_runs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                started_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                finished_at TEXT,
                sources_seen INTEGER NOT NULL DEFAULT 0,
                items_fetched INTEGER NOT NULL DEFAULT 0,
                items_inserted INTEGER NOT NULL DEFAULT 0,
                errors TEXT NOT NULL DEFAULT ''
            );
            """
        )
        _ensure_column(db, "sources", "last_checked_at", "TEXT")
        _ensure_column(db, "sources", "last_success_at", "TEXT")
        _ensure_column(db, "sources", "last_error", "TEXT")
        _ensure_column(db, "sources", "consecutive_failures", "INTEGER NOT NULL DEFAULT 0")
        _ensure_column(db, "sources", "etag", "TEXT")
        _ensure_column(db, "sources", "last_modified", "TEXT")
        _ensure_column(db, "sources", "next_attempt_at", "TEXT")
        if db.execute("SELECT 1 FROM workspaces LIMIT 1").fetchone() is None:
            db.execute(
                "INSERT INTO workspaces(name, description, topics) VALUES (?, ?, ?)",
                ("World Now", "Your starting workspace. Add anything you want to follow.", ""),
            )


def _ensure_column(db: sqlite3.Connection, table: str, column: str, definition: str) -> None:
    existing = {row["name"] for row in db.execute(f"PRAGMA table_info({table})")}
    if column not in existing:
        db.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")


def rows(query: str, params: tuple = ()) -> list[sqlite3.Row]:
    with connect() as db:
        return list(db.execute(query, params))


def execute(query: str, params: tuple = ()) -> int:
    with connect() as db:
        cursor = db.execute(query, params)
        return cursor.lastrowid or 0
