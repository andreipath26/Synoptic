import os
import json
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(os.getenv("SYNOPTIC_DATABASE", "synoptic.db"))
CATALOG_PATH = Path(__file__).with_name("services") / "source_catalog.json"
FALLBACK_GLOBAL_SOURCES = [
    ("GDELT Global Events", "https://data.gdeltproject.org/gdeltv2/lastupdate.txt", "gdelt", "multilingual", "global_aggregator", False),
    ("BBC World", "https://feeds.bbci.co.uk/news/world/rss.xml", "rss", "en", "international_broadcaster", False),
    ("Deutsche Welle World", "https://rss.dw.com/rdf/rss-en-world", "rss", "en", "international_broadcaster", False),
    ("Al Jazeera", "https://www.aljazeera.com/xml/rss/all.xml", "rss", "en", "international_broadcaster", False),
]


def _default_global_sources() -> list[tuple[str, str, str, str, str, bool]]:
    """Load the catalog's explicitly enabled first-run sources."""
    try:
        payload = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
        selected = [record for record in payload.get("sources", []) if record.get("default_enabled")]
        if selected:
            return [
                (
                    str(record["name"]),
                    str(record["url"]),
                    str(record.get("kind", "rss")),
                    ",".join(record.get("languages", [])),
                    str(record.get("source_category", "unknown")),
                    bool(record.get("primary_source", False)),
                )
                for record in selected
            ]
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return FALLBACK_GLOBAL_SOURCES


DEFAULT_GLOBAL_SOURCES = _default_global_sources()


def connect() -> sqlite3.Connection:
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db() -> None:
    with connect() as db:
        db.executescript(
            """
            CREATE TABLE IF NOT EXISTS schema_migrations (
                version INTEGER PRIMARY KEY,
                applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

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
                refresh_interval_minutes INTEGER NOT NULL DEFAULT 60,
                publisher_country TEXT,
                coverage_countries TEXT NOT NULL DEFAULT '',
                languages TEXT NOT NULL DEFAULT '',
                source_category TEXT NOT NULL DEFAULT 'unknown',
                source_family TEXT NOT NULL DEFAULT 'other',
                data_role TEXT NOT NULL DEFAULT 'observation',
                modality TEXT NOT NULL DEFAULT 'text',
                access_mode TEXT NOT NULL DEFAULT 'public',
                public_access INTEGER NOT NULL DEFAULT 1,
                requires_api_key INTEGER NOT NULL DEFAULT 0,
                license_notes TEXT NOT NULL DEFAULT '',
                primary_source INTEGER NOT NULL DEFAULT 0,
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
                language TEXT,
                script TEXT,
                country TEXT,
                region TEXT,
                geographic_scope TEXT,
                observation_type TEXT NOT NULL DEFAULT 'text',
                UNIQUE(workspace_id, content_hash)
            );

            CREATE TABLE IF NOT EXISTS evidence_fragments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                item_id INTEGER NOT NULL REFERENCES items(id) ON DELETE CASCADE,
                quote TEXT NOT NULL,
                locator TEXT NOT NULL DEFAULT '',
                evidence_type TEXT NOT NULL DEFAULT 'quote',
                locator_type TEXT NOT NULL DEFAULT 'text',
                source_url TEXT,
                page INTEGER,
                timestamp_start REAL,
                timestamp_end REAL,
                transformation TEXT NOT NULL DEFAULT 'direct_observation',
                confidence REAL NOT NULL DEFAULT 1.0,
                evidence_role TEXT NOT NULL DEFAULT 'observation',
                origin TEXT NOT NULL DEFAULT 'source',
                model_name TEXT,
                created_by TEXT,
                parent_evidence_id INTEGER REFERENCES evidence_fragments(id) ON DELETE SET NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(item_id, quote, locator)
            );

            CREATE TABLE IF NOT EXISTS evidence_locations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                evidence_id INTEGER NOT NULL REFERENCES evidence_fragments(id) ON DELETE CASCADE,
                locator_type TEXT NOT NULL,
                line_start INTEGER,
                line_end INTEGER,
                char_start INTEGER,
                char_end INTEGER,
                byte_start INTEGER,
                byte_end INTEGER,
                paragraph INTEGER,
                page INTEGER,
                slide INTEGER,
                row_start INTEGER,
                row_end INTEGER,
                column_start INTEGER,
                column_end INTEGER,
                frame_start INTEGER,
                frame_end INTEGER,
                timestamp_start REAL,
                timestamp_end REAL,
                json_path TEXT,
                region_json TEXT,
                locator_hash TEXT,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                CHECK (line_start IS NULL OR line_start >= 1),
                CHECK (line_end IS NULL OR line_end >= 1),
                CHECK (char_start IS NULL OR char_start >= 0),
                CHECK (char_end IS NULL OR char_end >= 0),
                CHECK (byte_start IS NULL OR byte_start >= 0),
                CHECK (byte_end IS NULL OR byte_end >= 0),
                CHECK (paragraph IS NULL OR paragraph >= 1),
                CHECK (page IS NULL OR page >= 1),
                CHECK (slide IS NULL OR slide >= 1),
                CHECK (row_start IS NULL OR row_start >= 1),
                CHECK (row_end IS NULL OR row_end >= 1),
                CHECK (column_start IS NULL OR column_start >= 1),
                CHECK (column_end IS NULL OR column_end >= 1),
                CHECK (frame_start IS NULL OR frame_start >= 0),
                CHECK (frame_end IS NULL OR frame_end >= 0),
                CHECK (timestamp_start IS NULL OR timestamp_start >= 0),
                CHECK (timestamp_end IS NULL OR timestamp_end >= 0)
            );

            CREATE TABLE IF NOT EXISTS claims (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                statement TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'open',
                verification_status TEXT NOT NULL DEFAULT 'unresolved',
                origin TEXT NOT NULL DEFAULT 'user',
                confidence REAL,
                notes TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                CHECK (status IN ('open', 'reviewed', 'archived')),
                CHECK (verification_status IN ('unresolved', 'supported_by_evidence', 'contradicted_by_evidence', 'mixed_evidence')),
                CHECK (origin IN ('user', 'extracted', 'inferred', 'model_generated')),
                CHECK (confidence IS NULL OR (confidence >= 0 AND confidence <= 1))
            );

            CREATE TABLE IF NOT EXISTS claim_evidence (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                claim_id INTEGER NOT NULL REFERENCES claims(id) ON DELETE CASCADE,
                evidence_id INTEGER NOT NULL REFERENCES evidence_fragments(id) ON DELETE CASCADE,
                stance TEXT NOT NULL,
                relation_type TEXT NOT NULL DEFAULT 'direct',
                rationale TEXT NOT NULL DEFAULT '',
                confidence REAL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(claim_id, evidence_id),
                CHECK (stance IN ('support', 'contradict', 'neutral')),
                CHECK (relation_type IN ('direct', 'derived', 'context')),
                CHECK (confidence IS NULL OR (confidence >= 0 AND confidence <= 1))
            );

            CREATE TABLE IF NOT EXISTS annotations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                target_type TEXT NOT NULL,
                target_id INTEGER NOT NULL,
                annotation_type TEXT NOT NULL DEFAULT 'note',
                body TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                CHECK (target_type IN ('claim', 'evidence', 'item')),
                CHECK (annotation_type IN ('note', 'highlight', 'question', 'decision', 'correction'))
            );

            CREATE INDEX IF NOT EXISTS idx_claims_workspace ON claims(workspace_id, updated_at DESC);
            CREATE INDEX IF NOT EXISTS idx_claim_evidence_claim ON claim_evidence(claim_id);
            CREATE INDEX IF NOT EXISTS idx_claim_evidence_evidence ON claim_evidence(evidence_id);
            CREATE INDEX IF NOT EXISTS idx_annotations_target ON annotations(workspace_id, target_type, target_id);

            CREATE TABLE IF NOT EXISTS research_questions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                question TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'open',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE VIRTUAL TABLE IF NOT EXISTS item_search USING fts5(
                title, summary, matched_topics, language, country, region,
                content='items', content_rowid='id', tokenize='unicode61'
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

            CREATE TABLE IF NOT EXISTS raw_observations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                source_id INTEGER NOT NULL REFERENCES sources(id) ON DELETE CASCADE,
                ingestion_run_id INTEGER REFERENCES ingestion_runs(id) ON DELETE SET NULL,
                payload TEXT NOT NULL,
                content_hash TEXT NOT NULL,
                collected_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                parser_version TEXT NOT NULL DEFAULT 'synoptic-0.2',
                complete INTEGER NOT NULL DEFAULT 1,
                UNIQUE(source_id, content_hash)
            );

            CREATE TABLE IF NOT EXISTS provenance_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                item_id INTEGER NOT NULL REFERENCES items(id) ON DELETE CASCADE,
                raw_observation_id INTEGER REFERENCES raw_observations(id) ON DELETE SET NULL,
                transformation TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS source_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                source_id INTEGER NOT NULL REFERENCES sources(id) ON DELETE CASCADE,
                event_type TEXT NOT NULL,
                previous_url TEXT,
                previous_status TEXT,
                content_hash TEXT,
                details TEXT NOT NULL DEFAULT '',
                occurred_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS locations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                label TEXT NOT NULL,
                kind TEXT NOT NULL DEFAULT 'mentioned',
                country_code TEXT,
                region_code TEXT,
                latitude REAL,
                longitude REAL,
                provenance TEXT NOT NULL DEFAULT 'explicit',
                confidence REAL NOT NULL DEFAULT 1.0,
                resolution_status TEXT NOT NULL DEFAULT 'unresolved',
                verified INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(workspace_id, label, latitude, longitude)
            );

            CREATE TABLE IF NOT EXISTS item_locations (
                item_id INTEGER NOT NULL REFERENCES items(id) ON DELETE CASCADE,
                location_id INTEGER NOT NULL REFERENCES locations(id) ON DELETE CASCADE,
                relation TEXT NOT NULL DEFAULT 'mentioned',
                evidence_id INTEGER REFERENCES evidence_fragments(id) ON DELETE SET NULL,
                PRIMARY KEY(item_id, location_id, relation)
            );

            CREATE TABLE IF NOT EXISTS area_observations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                location_id INTEGER NOT NULL REFERENCES locations(id) ON DELETE CASCADE,
                item_id INTEGER REFERENCES items(id) ON DELETE SET NULL,
                observation_type TEXT NOT NULL,
                severity TEXT NOT NULL DEFAULT 'unknown',
                status TEXT NOT NULL DEFAULT 'reported',
                observed_at TEXT,
                confidence REAL NOT NULL DEFAULT 0.5,
                details TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS route_queries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                waypoints TEXT NOT NULL,
                radius_km REAL NOT NULL DEFAULT 25,
                result_count INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS planned_routes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                name TEXT NOT NULL DEFAULT '',
                profile TEXT NOT NULL DEFAULT 'driving',
                waypoints TEXT NOT NULL,
                route_json TEXT NOT NULL DEFAULT '{}',
                status TEXT NOT NULL DEFAULT 'active',
                last_refreshed_at TEXT,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                CHECK (status IN ('active', 'paused', 'archived'))
            );

            CREATE TABLE IF NOT EXISTS route_updates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                route_id INTEGER NOT NULL REFERENCES planned_routes(id) ON DELETE CASCADE,
                update_type TEXT NOT NULL,
                severity TEXT NOT NULL DEFAULT 'unknown',
                summary TEXT NOT NULL,
                item_id INTEGER REFERENCES items(id) ON DELETE SET NULL,
                distance_km REAL,
                observed_at TEXT,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS collection_locks (
                workspace_id INTEGER PRIMARY KEY REFERENCES workspaces(id) ON DELETE CASCADE,
                token TEXT NOT NULL,
                acquired_at TEXT NOT NULL,
                expires_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS source_health_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                source_id INTEGER NOT NULL REFERENCES sources(id) ON DELETE CASCADE,
                ingestion_run_id INTEGER REFERENCES ingestion_runs(id) ON DELETE SET NULL,
                status TEXT NOT NULL,
                checked_at TEXT NOT NULL,
                latency_ms INTEGER,
                items_fetched INTEGER NOT NULL DEFAULT 0,
                error TEXT NOT NULL DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS scheduled_jobs (
                id TEXT PRIMARY KEY,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                source_id INTEGER REFERENCES sources(id) ON DELETE CASCADE,
                kind TEXT NOT NULL DEFAULT 'source_collection',
                interval_minutes INTEGER NOT NULL DEFAULT 60,
                next_run_at TEXT,
                last_run_at TEXT,
                last_status TEXT,
                misfire_policy TEXT NOT NULL DEFAULT 'run_once',
                enabled INTEGER NOT NULL DEFAULT 1,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS clusters (
                id TEXT PRIMARY KEY,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                reason TEXT NOT NULL,
                shared_tokens TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS cluster_items (
                cluster_id TEXT NOT NULL REFERENCES clusters(id) ON DELETE CASCADE,
                item_id INTEGER NOT NULL REFERENCES items(id) ON DELETE CASCADE,
                PRIMARY KEY (cluster_id, item_id)
            );

            CREATE TABLE IF NOT EXISTS entities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                name TEXT NOT NULL,
                entity_type TEXT NOT NULL,
                confidence REAL NOT NULL DEFAULT 0.5,
                UNIQUE(workspace_id, name, entity_type)
            );

            CREATE TABLE IF NOT EXISTS item_entities (
                item_id INTEGER NOT NULL REFERENCES items(id) ON DELETE CASCADE,
                entity_id INTEGER NOT NULL REFERENCES entities(id) ON DELETE CASCADE,
                start_offset INTEGER,
                end_offset INTEGER,
                PRIMARY KEY (item_id, entity_id)
            );

            CREATE TABLE IF NOT EXISTS relationships (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                left_entity_id INTEGER NOT NULL REFERENCES entities(id) ON DELETE CASCADE,
                right_entity_id INTEGER NOT NULL REFERENCES entities(id) ON DELETE CASCADE,
                relation TEXT NOT NULL,
                item_id INTEGER REFERENCES items(id) ON DELETE SET NULL,
                confidence REAL NOT NULL DEFAULT 0.5,
                UNIQUE(workspace_id, left_entity_id, right_entity_id, relation, item_id)
            );

            CREATE TABLE IF NOT EXISTS timeline_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                item_id INTEGER NOT NULL REFERENCES items(id) ON DELETE CASCADE,
                event_time TEXT,
                title TEXT NOT NULL,
                source_id INTEGER NOT NULL REFERENCES sources(id) ON DELETE CASCADE,
                UNIQUE(workspace_id, item_id)
            );

            CREATE TABLE IF NOT EXISTS item_relations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                item_id INTEGER NOT NULL REFERENCES items(id) ON DELETE CASCADE,
                related_item_id INTEGER NOT NULL REFERENCES items(id) ON DELETE CASCADE,
                relation_type TEXT NOT NULL,
                confidence REAL NOT NULL DEFAULT 1.0,
                rationale TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(item_id, related_item_id, relation_type),
                CHECK(item_id <> related_item_id)
            );

            CREATE TABLE IF NOT EXISTS follows (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                name TEXT NOT NULL, description TEXT NOT NULL DEFAULT '', scope TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'active', config_json TEXT NOT NULL DEFAULT '{}',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS research_projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                name TEXT NOT NULL, description TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'active',
                config_json TEXT NOT NULL DEFAULT '{}', created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS incidents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                title TEXT NOT NULL, description TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'open',
                started_at TEXT, ended_at TEXT, current_assessment TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS field_tracks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                name TEXT NOT NULL, description TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'active',
                config_json TEXT NOT NULL DEFAULT '{}', created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS idea_tracks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                name TEXT NOT NULL, description TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'active',
                config_json TEXT NOT NULL DEFAULT '{}', created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS workflow_links (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                workflow_type TEXT NOT NULL, workflow_id INTEGER NOT NULL,
                target_type TEXT NOT NULL, target_id INTEGER NOT NULL,
                relation TEXT NOT NULL DEFAULT 'related', note TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(workflow_type, workflow_id, target_type, target_id, relation)
            );
            CREATE TABLE IF NOT EXISTS workflow_tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                workflow_type TEXT NOT NULL, workflow_id INTEGER NOT NULL,
                title TEXT NOT NULL, description TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'open',
                due_at TEXT, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS follow_rules (
                id INTEGER PRIMARY KEY AUTOINCREMENT, workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                follow_id INTEGER NOT NULL REFERENCES follows(id) ON DELETE CASCADE, include_terms TEXT NOT NULL DEFAULT '[]',
                exclude_terms TEXT NOT NULL DEFAULT '[]', alert_policy TEXT NOT NULL DEFAULT '{}', retention_days INTEGER,
                enabled INTEGER NOT NULL DEFAULT 1, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, UNIQUE(follow_id)
            );
            CREATE TABLE IF NOT EXISTS workflow_alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT, workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                workflow_type TEXT NOT NULL, workflow_id INTEGER NOT NULL, item_id INTEGER REFERENCES items(id) ON DELETE SET NULL,
                reason TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'new', created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, acknowledged_at TEXT
            );
            CREATE TABLE IF NOT EXISTS research_hypotheses (
                id INTEGER PRIMARY KEY AUTOINCREMENT, workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                research_id INTEGER NOT NULL REFERENCES research_projects(id) ON DELETE CASCADE, statement TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'open', confidence REAL, notes TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS incident_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT, workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                incident_id INTEGER NOT NULL REFERENCES incidents(id) ON DELETE CASCADE, item_id INTEGER REFERENCES items(id) ON DELETE SET NULL,
                event_time TEXT, event_type TEXT NOT NULL DEFAULT 'observation', summary TEXT NOT NULL,
                source_id INTEGER REFERENCES sources(id) ON DELETE SET NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS field_reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT, workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                field_id INTEGER NOT NULL REFERENCES field_tracks(id) ON DELETE CASCADE, title TEXT NOT NULL, body TEXT NOT NULL DEFAULT '',
                latitude REAL, longitude REAL, observed_at TEXT, status TEXT NOT NULL DEFAULT 'queued',
                evidence_id INTEGER REFERENCES evidence_fragments(id) ON DELETE SET NULL, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, synced_at TEXT
            );
            CREATE TABLE IF NOT EXISTS offline_queue (
                id INTEGER PRIMARY KEY AUTOINCREMENT, workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                operation TEXT NOT NULL, payload TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'queued', attempts INTEGER NOT NULL DEFAULT 0,
                last_error TEXT NOT NULL DEFAULT '', created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, processed_at TEXT
            );
            CREATE TABLE IF NOT EXISTS command_sessions (
                id TEXT PRIMARY KEY,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                command_text TEXT NOT NULL, command_fingerprint TEXT NOT NULL, intent TEXT NOT NULL,
                slots_json TEXT NOT NULL DEFAULT '{}', explanation TEXT NOT NULL DEFAULT '', token_hash TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending', created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                expires_at TEXT NOT NULL, completed_at TEXT,
                CHECK (status IN ('pending', 'confirmed', 'cancelled', 'expired'))
            );
            CREATE INDEX IF NOT EXISTS idx_command_sessions_workspace ON command_sessions(workspace_id, created_at DESC);
            CREATE TABLE IF NOT EXISTS command_audit_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                workspace_id INTEGER NOT NULL REFERENCES workspaces(id) ON DELETE CASCADE,
                session_id TEXT REFERENCES command_sessions(id) ON DELETE SET NULL,
                event_type TEXT NOT NULL, intent TEXT NOT NULL, command_text TEXT NOT NULL,
                outcome TEXT NOT NULL, details_json TEXT NOT NULL DEFAULT '{}',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE INDEX IF NOT EXISTS idx_command_audit_workspace ON command_audit_events(workspace_id, created_at DESC);
            """
        )
        _ensure_column(db, "sources", "last_checked_at", "TEXT")
        _ensure_column(db, "sources", "last_success_at", "TEXT")
        _ensure_column(db, "sources", "last_error", "TEXT")
        _ensure_column(db, "sources", "consecutive_failures", "INTEGER NOT NULL DEFAULT 0")
        _ensure_column(db, "sources", "etag", "TEXT")
        _ensure_column(db, "sources", "last_modified", "TEXT")
        _ensure_column(db, "sources", "next_attempt_at", "TEXT")
        _ensure_column(db, "sources", "refresh_interval_minutes", "INTEGER NOT NULL DEFAULT 60")
        _ensure_column(db, "sources", "publisher_country", "TEXT")
        _ensure_column(db, "sources", "coverage_countries", "TEXT NOT NULL DEFAULT ''")
        _ensure_column(db, "sources", "languages", "TEXT NOT NULL DEFAULT ''")
        _ensure_column(db, "sources", "source_category", "TEXT NOT NULL DEFAULT 'unknown'")
        _ensure_column(db, "sources", "source_family", "TEXT NOT NULL DEFAULT 'other'")
        _ensure_column(db, "sources", "data_role", "TEXT NOT NULL DEFAULT 'observation'")
        _ensure_column(db, "sources", "modality", "TEXT NOT NULL DEFAULT 'text'")
        _ensure_column(db, "sources", "access_mode", "TEXT NOT NULL DEFAULT 'public'")
        _ensure_column(db, "sources", "public_access", "INTEGER NOT NULL DEFAULT 1")
        _ensure_column(db, "sources", "requires_api_key", "INTEGER NOT NULL DEFAULT 0")
        _ensure_column(db, "sources", "license_notes", "TEXT NOT NULL DEFAULT ''")
        _ensure_column(db, "sources", "deleted_at", "TEXT")
        _ensure_column(db, "sources", "primary_source", "INTEGER NOT NULL DEFAULT 0")
        _ensure_column(db, "items", "language", "TEXT")
        _ensure_column(db, "items", "script", "TEXT")
        _ensure_column(db, "items", "country", "TEXT")
        _ensure_column(db, "items", "region", "TEXT")
        _ensure_column(db, "items", "geographic_scope", "TEXT")
        _ensure_column(db, "items", "observation_type", "TEXT NOT NULL DEFAULT 'text'")
        _ensure_column(db, "evidence_fragments", "evidence_type", "TEXT NOT NULL DEFAULT 'quote'")
        _ensure_column(db, "evidence_fragments", "locator_type", "TEXT NOT NULL DEFAULT 'text'")
        _ensure_column(db, "evidence_fragments", "source_url", "TEXT")
        _ensure_column(db, "evidence_fragments", "page", "INTEGER")
        _ensure_column(db, "evidence_fragments", "timestamp_start", "REAL")
        _ensure_column(db, "evidence_fragments", "timestamp_end", "REAL")
        _ensure_column(db, "evidence_fragments", "transformation", "TEXT NOT NULL DEFAULT 'direct_observation'")
        _ensure_column(db, "evidence_fragments", "confidence", "REAL NOT NULL DEFAULT 1.0")
        _ensure_column(db, "evidence_fragments", "evidence_role", "TEXT NOT NULL DEFAULT 'observation'")
        _ensure_column(db, "evidence_fragments", "origin", "TEXT NOT NULL DEFAULT 'source'")
        _ensure_column(db, "evidence_fragments", "model_name", "TEXT")
        _ensure_column(db, "evidence_fragments", "created_by", "TEXT")
        _ensure_column(db, "evidence_fragments", "parent_evidence_id", "INTEGER")
        _ensure_column(db, "entities", "canonical_name", "TEXT")
        _ensure_column(db, "entities", "aliases", "TEXT NOT NULL DEFAULT '[]'")
        _ensure_column(db, "entities", "stable_id", "TEXT")
        _ensure_column(db, "locations", "resolution_status", "TEXT NOT NULL DEFAULT 'unresolved'")
        _ensure_column(db, "locations", "verified", "INTEGER NOT NULL DEFAULT 0")
        _run_migrations(db)
        db.execute(
            """INSERT OR REPLACE INTO item_search(rowid, title, summary, matched_topics, language, country, region)
               SELECT id, title, summary, matched_topics, language, country, region FROM items"""
        )
        if db.execute("SELECT 1 FROM workspaces LIMIT 1").fetchone() is None:
            db.execute(
                "INSERT INTO workspaces(name, description, topics) VALUES (?, ?, ?)",
                ("World Now", "Your starting workspace. Add anything you want to follow.", ""),
            )
        world_workspace = db.execute("SELECT id FROM workspaces WHERE name = ? ORDER BY id LIMIT 1", ("World Now",)).fetchone()
        if world_workspace:
            for name, url, kind, language, category, primary_source in DEFAULT_GLOBAL_SOURCES:
                db.execute(
                    """INSERT OR IGNORE INTO sources(
                        workspace_id, name, url, kind, languages, source_category, primary_source
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)""",
                    (world_workspace[0], name, url, kind, language, category, int(primary_source)),
                )
                db.execute(
                    "UPDATE sources SET url = ?, kind = ?, languages = ?, source_category = ?, primary_source = ? WHERE workspace_id = ? AND name = ?",
                    (url, kind, language, category, int(primary_source), world_workspace[0], name),
                )
        db.execute(
            """INSERT OR IGNORE INTO scheduled_jobs
               (id, workspace_id, source_id, interval_minutes, next_run_at)
               SELECT 'source:' || id, workspace_id, id, refresh_interval_minutes, next_attempt_at
               FROM sources"""
        )


def _ensure_column(db: sqlite3.Connection, table: str, column: str, definition: str) -> None:
    existing = {row["name"] for row in db.execute(f"PRAGMA table_info({table})")}
    if column not in existing:
        db.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")


def _run_migrations(db: sqlite3.Connection) -> None:
    """Apply explicit, idempotent schema migrations after baseline creation."""
    applied = {row[0] for row in db.execute("SELECT version FROM schema_migrations")}
    if 1 not in applied:
        # Older databases created evidence_locations with evidence_id UNIQUE.
        # Rebuild the table so one evidence fragment can have multiple typed
        # locators while preserving every existing row.
        all_columns = [
            "id", "evidence_id", "locator_type", "line_start", "line_end", "char_start",
            "char_end", "byte_start", "byte_end", "paragraph", "page", "slide", "row_start",
            "row_end", "column_start", "column_end", "frame_start", "frame_end",
            "timestamp_start", "timestamp_end", "json_path", "region_json", "locator_hash",
            "created_at",
        ]
        db.execute("ALTER TABLE evidence_locations RENAME TO evidence_locations_legacy")
        db.execute(
            """CREATE TABLE evidence_locations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                evidence_id INTEGER NOT NULL REFERENCES evidence_fragments(id) ON DELETE CASCADE,
                locator_type TEXT NOT NULL,
                line_start INTEGER, line_end INTEGER, char_start INTEGER, char_end INTEGER,
                byte_start INTEGER, byte_end INTEGER, paragraph INTEGER, page INTEGER,
                slide INTEGER, row_start INTEGER, row_end INTEGER, column_start INTEGER,
                column_end INTEGER, frame_start INTEGER, frame_end INTEGER,
                timestamp_start REAL, timestamp_end REAL, json_path TEXT, region_json TEXT,
                locator_hash TEXT, created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                CHECK (line_start IS NULL OR line_start >= 1),
                CHECK (line_end IS NULL OR line_end >= 1),
                CHECK (char_start IS NULL OR char_start >= 0),
                CHECK (char_end IS NULL OR char_end >= 0),
                CHECK (byte_start IS NULL OR byte_start >= 0),
                CHECK (byte_end IS NULL OR byte_end >= 0),
                CHECK (paragraph IS NULL OR paragraph >= 1),
                CHECK (page IS NULL OR page >= 1),
                CHECK (slide IS NULL OR slide >= 1),
                CHECK (row_start IS NULL OR row_start >= 1),
                CHECK (row_end IS NULL OR row_end >= 1),
                CHECK (column_start IS NULL OR column_start >= 1),
                CHECK (column_end IS NULL OR column_end >= 1),
                CHECK (frame_start IS NULL OR frame_start >= 0),
                CHECK (frame_end IS NULL OR frame_end >= 0),
                CHECK (timestamp_start IS NULL OR timestamp_start >= 0),
                CHECK (timestamp_end IS NULL OR timestamp_end >= 0)
            )"""
        )
        legacy_columns = {row[1] for row in db.execute("PRAGMA table_info(evidence_locations_legacy)")}
        copy_columns = [column for column in all_columns if column in legacy_columns]
        column_sql = ", ".join(copy_columns)
        db.execute(f"INSERT INTO evidence_locations ({column_sql}) SELECT {column_sql} FROM evidence_locations_legacy")
        db.execute("DROP TABLE evidence_locations_legacy")
        db.execute("INSERT INTO schema_migrations(version) VALUES (1)")


def rows(query: str, params: tuple = ()) -> list[sqlite3.Row]:
    with connect() as db:
        return list(db.execute(query, params))


def execute(query: str, params: tuple = ()) -> int:
    with connect() as db:
        cursor = db.execute(query, params)
        return cursor.lastrowid or 0
