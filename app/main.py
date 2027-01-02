import asyncio
from dataclasses import asdict
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import os
import json
import secrets
import time
import uuid
from datetime import datetime, timedelta, timezone
from contextlib import asynccontextmanager
from pathlib import Path
import re
import sqlite3
from urllib.parse import quote_plus, urlparse

from fastapi import FastAPI, HTTPException, Query, UploadFile, File
from fastapi.responses import JSONResponse, Response
from fastapi.staticfiles import StaticFiles

from app.db import connect, execute, init_db, rows
from app.schemas import (
    CommandRequest,
    EvidenceCreate,
    GoogleNewsSourceCreate,
    IngestionResult,
    Item,
    Source,
    SourceCreate,
    SourceUpdate,
    Workspace,
    WorkspaceCreate,
    WorkspaceUpdate,
    ResearchQuestionCreate,
    ClaimCreate,
    AnnotationCreate,
    WorkflowCreate,
    WorkflowLinkCreate,
    WorkflowTaskCreate,
)
from app.services.commands import help_text, interpret
from app.services.connectors import collect_source
from app.services.discovery import catalog_metadata, discover_sources as discover_catalog_sources
from app.services.source_directory import directory_metadata, search_directories
from app.services.reliability import RetryPolicy, run_with_retries
from app.services.public_data import connector_specs
from app.services.searxng import search as search_searxng
from app.services.wikidata import search as search_wikidata
from app.services.clustering import cluster_items, suggest_incidents
from app.services.entities import extract_entities, relationships_for_item, normalize_entities, normalize_relationships
from app.services.matching import match_topics, normalise_topics
from app.services.claims import create_claim as service_create_claim, get_claim as service_get_claim, link_claim_evidence, claim_evidence as service_claim_evidence, list_claims as service_list_claims, add_annotation as service_add_annotation, list_annotations as service_list_annotations, create_evidence_location as service_create_evidence_location, get_evidence_location as service_get_evidence_location, list_evidence_locations as service_list_evidence_locations
from app.services.workflows import create_workflow, list_workflows, get_workflow, link_workflow, add_task, set_workflow_status, evaluate_follow
from app.services.geospatial import extract_locations, haversine_km, normalize_location, validate_coordinates
from app.services.routing import RoutingError, fetch_route, normalize_waypoints
from app.services.geocoding import GeocodingError, geocode
from app.services.rss import fetch_feed, fetch_gdelt_events
from app.services.web import discover_feeds, fetch_webpage
from app.services.local_files import MAX_FILE_BYTES, ingest_local_file
from app.services.extended_ingestion import normalize_webhook
from app.services.media_tools import extract_keyframes, transcribe_audio, image_region_evidence, MediaToolError
from app.services.network_policy import OutboundURLPolicyError, validate_public_http_url
from app.version import __version__

@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    if os.getenv("SYNOPTIC_AUTO_INGEST", "1").lower() not in {"0", "false", "no"}:
        world = rows("SELECT id FROM workspaces WHERE name = ? ORDER BY id LIMIT 1", ("World Now",))
        if world and not rows("SELECT id FROM items WHERE workspace_id = ? LIMIT 1", (world[0]["id"],)):
            try:
                await asyncio.wait_for(asyncio.to_thread(ingest_workspace, world[0]["id"]), timeout=30)
            except Exception:
                # Startup must remain available when the network or a public source is down.
                pass
    scheduler_task = None
    if os.getenv("SYNOPTIC_SCHEDULER_ENABLED", "1").lower() not in {"0", "false", "no"}:
        scheduler_task = asyncio.create_task(_scheduler_loop())
    try:
        yield
    finally:
        if scheduler_task:
            scheduler_task.cancel()
            await asyncio.gather(scheduler_task, return_exceptions=True)


app = FastAPI(title="Synoptic", version=__version__, lifespan=lifespan)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _acquire_collection_lock(workspace_id: int) -> str:
    now = datetime.now(timezone.utc)
    existing = rows("SELECT token, expires_at FROM collection_locks WHERE workspace_id = ?", (workspace_id,))
    if existing:
        try:
            expires = datetime.fromisoformat(existing[0]["expires_at"])
        except ValueError:
            expires = now
        if expires > now:
            raise HTTPException(409, "This workspace is already being collected")
    token = uuid.uuid4().hex
    execute(
        """INSERT OR REPLACE INTO collection_locks(workspace_id, token, acquired_at, expires_at)
           VALUES (?, ?, ?, ?)""",
        (workspace_id, token, now.isoformat(), (now + timedelta(minutes=15)).isoformat()),
    )
    return token


def _release_collection_lock(workspace_id: int, token: str) -> None:
    execute("DELETE FROM collection_locks WHERE workspace_id = ? AND token = ?", (workspace_id, token))


def _health_event(workspace_id: int, source_id: int, run_id: int, status: str, checked_at: str, latency_ms: int, items_fetched: int = 0, error: str = "") -> None:
    execute(
        """INSERT INTO source_health_events
           (workspace_id, source_id, ingestion_run_id, status, checked_at, latency_ms, items_fetched, error)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        (workspace_id, source_id, run_id, status, checked_at, latency_ms, items_fetched, error[:500]),
    )


def _workspace(row) -> Workspace:
    return Workspace(
        id=row["id"],
        name=row["name"],
        description=row["description"],
        topics=[topic for topic in row["topics"].split("\n") if topic],
        created_at=row["created_at"],
    )


def _source(row) -> Source:
    value = dict(row)
    value.setdefault("etag", None)
    value.setdefault("last_modified", None)
    value.setdefault("next_attempt_at", None)
    value["coverage_countries"] = [item for item in (value.get("coverage_countries") or "").split(",") if item]
    value["languages"] = [item for item in (value.get("languages") or "").split(",") if item]
    value["primary_source"] = bool(value.get("primary_source"))
    value["public_access"] = bool(value.get("public_access", 1))
    value["requires_api_key"] = bool(value.get("requires_api_key", 0))
    return Source(**value)


def _item(row) -> Item:
    return Item(
        id=row["id"],
        workspace_id=row["workspace_id"],
        source_id=row["source_id"],
        title=row["title"],
        url=row["url"],
        summary=row["summary"],
        published_at=row["published_at"],
        matched_topics=[topic for topic in row["matched_topics"].split("\n") if topic],
        collected_at=row["collected_at"],
        language=row["language"],
        script=row["script"],
        country=row["country"],
        region=row["region"],
        geographic_scope=row["geographic_scope"],
        observation_type=row["observation_type"],
    )


def _persist_parser_location(db, workspace_id: int, item_id: int, item) -> None:
    """Turn parser locator metadata into inspectable first-class evidence."""
    metadata = getattr(item, "locator_metadata", None)
    if not isinstance(metadata, dict):
        return
    locator = str(metadata.get("locator") or "").strip()
    if not locator:
        return
    cursor = db.execute(
        """INSERT OR IGNORE INTO evidence_fragments
           (workspace_id, item_id, quote, locator, evidence_type, locator_type, source_url, page, transformation, confidence)
           VALUES (?, ?, ?, ?, 'extraction', ?, ?, ?, 'parser_normalisation', 1.0)""",
        (workspace_id, item_id, item.summary[:20_000], locator,
         str(metadata.get("locator_type") or "document"), item.url, metadata.get("page")),
    )
    evidence_row = db.execute(
        "SELECT id FROM evidence_fragments WHERE workspace_id = ? AND item_id = ? AND quote = ? AND locator = ?",
        (workspace_id, item_id, item.summary[:20_000], locator),
    ).fetchone()
    if evidence_row is None:
        return
    location = {key: metadata[key] for key in (
        "line_start", "line_end", "char_start", "char_end", "page", "paragraph", "row_start", "row_end", "json_path", "frame_start", "frame_end", "timestamp_start", "timestamp_end"
    ) if key in metadata}
    if location:
        try:
            service_create_evidence_location(db, evidence_row[0], str(metadata.get("locator_type") or "document"), **location)
        except ValueError as exc:
            raise ValueError(f"Invalid parser evidence location for item {item_id}: {exc}") from exc


def _persist_extracted_locations(db, workspace_id: int, item_id: int, title: str, summary: str, source_url: str) -> None:
    """Persist explicit coordinate and named-place entities without guessing geometry."""
    for mention in extract_locations(f"{title}\n{summary}", source=source_url):
        db.execute(
            "INSERT OR IGNORE INTO locations(workspace_id, label, kind, country_code, region_code, latitude, longitude, provenance, confidence, resolution_status, verified) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                workspace_id,
                mention.text,
                mention.kind,
                mention.country_code,
                mention.region_code,
                mention.latitude,
                mention.longitude,
                json.dumps(mention.provenance.to_dict(), ensure_ascii=False),
                mention.confidence,
                "resolved" if mention.latitude is not None else "unresolved",
                0,
            ),
        )
        location = db.execute(
            "SELECT id FROM locations WHERE workspace_id = ? AND label = ? AND latitude IS ? AND longitude IS ? ORDER BY id DESC LIMIT 1",
            (workspace_id, mention.text, mention.latitude, mention.longitude),
        ).fetchone()
        if location:
            db.execute("INSERT OR IGNORE INTO item_locations(item_id, location_id, relation) VALUES (?, ?, 'mentioned')", (item_id, location[0]))


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "synoptic", "version": __version__}


@app.post("/api/workspaces", response_model=Workspace, status_code=201)
def create_workspace(payload: WorkspaceCreate) -> Workspace:
    topics = normalise_topics(payload.topics)
    workspace_id = execute(
        "INSERT INTO workspaces(name, description, topics) VALUES (?, ?, ?)",
        (payload.name.strip(), payload.description.strip(), "\n".join(topics)),
    )
    return _workspace(rows("SELECT * FROM workspaces WHERE id = ?", (workspace_id,))[0])


@app.get("/api/workspaces", response_model=list[Workspace])
def list_workspaces() -> list[Workspace]:
    return [_workspace(row) for row in rows("SELECT * FROM workspaces ORDER BY id DESC")]


@app.patch("/api/workspaces/{workspace_id}", response_model=Workspace)
def update_workspace(workspace_id: int, payload: WorkspaceUpdate) -> Workspace:
    workspace_rows = rows("SELECT * FROM workspaces WHERE id = ?", (workspace_id,))
    if not workspace_rows:
        raise HTTPException(404, "Workspace not found")
    changes = payload.model_dump(exclude_none=True)
    if "topics" in changes:
        changes["topics"] = "\n".join(normalise_topics(changes["topics"]))
    if changes:
        assignments = ", ".join(f"{key} = ?" for key in changes)
        execute(
            f"UPDATE workspaces SET {assignments} WHERE id = ?",
            tuple([*changes.values(), workspace_id]),
        )
    return _workspace(rows("SELECT * FROM workspaces WHERE id = ?", (workspace_id,))[0])


@app.post("/api/workspaces/{workspace_id}/sources", response_model=Source, status_code=201)
def add_source(workspace_id: int, payload: SourceCreate) -> Source:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    try:
        source_id = execute(
            """INSERT INTO sources(workspace_id, name, url, kind, publisher_country,
               coverage_countries, languages, source_category, source_family, data_role,
               modality, access_mode, public_access, requires_api_key, license_notes,
               primary_source, refresh_interval_minutes)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (workspace_id, payload.name.strip(), str(payload.url), payload.kind,
             payload.publisher_country, ",".join(payload.coverage_countries),
             ",".join(payload.languages), payload.source_category, payload.source_family,
             payload.data_role, payload.modality, payload.access_mode, int(payload.public_access),
             int(payload.requires_api_key), payload.license_notes, int(payload.primary_source),
             payload.refresh_interval_minutes),
        )
    except Exception as exc:
        if "UNIQUE constraint" in str(exc):
            raise HTTPException(409, "This source is already in the workspace") from exc
        raise
    execute(
        """INSERT OR IGNORE INTO scheduled_jobs
           (id, workspace_id, source_id, interval_minutes, next_run_at)
           VALUES (?, ?, ?, ?, NULL)""",
        (f"source:{source_id}", workspace_id, source_id, payload.refresh_interval_minutes),
    )
    execute("INSERT INTO source_history(workspace_id, source_id, event_type, previous_url, details) VALUES (?, ?, 'created', ?, ?)", (workspace_id, source_id, str(payload.url), payload.name.strip()))
    return _source(rows("SELECT * FROM sources WHERE id = ?", (source_id,))[0])


@app.post("/api/workspaces/{workspace_id}/sources/google-news", response_model=Source, status_code=201)
def add_google_news_source(workspace_id: int, payload: GoogleNewsSourceCreate) -> Source:
    country = payload.country.upper()
    language = payload.language.lower()
    url = (
        "https://news.google.com/rss/search?"
        f"q={quote_plus(payload.query.strip())}&hl={language}&gl={country}&ceid={country}:{language}"
    )
    return add_source(
        workspace_id,
        SourceCreate(
            name=f"Google News — {payload.query.strip()}",
            url=url,
            kind="google_news",
            languages=[language],
            coverage_countries=[country],
            source_category="news_aggregator",
            refresh_interval_minutes=payload.refresh_interval_minutes,
        ),
    )


@app.patch("/api/workspaces/{workspace_id}/sources/{source_id}", response_model=Source)
def update_source(workspace_id: int, source_id: int, payload: SourceUpdate) -> Source:
    source_rows = rows(
        "SELECT * FROM sources WHERE id = ? AND workspace_id = ?", (source_id, workspace_id)
    )
    if not source_rows:
        raise HTTPException(404, "Source not found")
    before = dict(source_rows[0])
    changes = payload.model_dump(exclude_none=True)
    if not changes:
        return _source(source_rows[0])
    values = []
    assignments = []
    for key, value in changes.items():
        assignments.append(f"{key} = ?")
        if key == "url":
            values.append(str(value))
        elif key in {"coverage_countries", "languages"}:
            values.append(",".join(value))
        elif key in {"primary_source", "public_access", "requires_api_key"}:
            values.append(int(value))
        else:
            values.append(value)
    if "url" in changes or "kind" in changes:
        assignments.extend(["etag = NULL", "last_modified = NULL"])
    values.extend([source_id, workspace_id])
    try:
        execute(
            f"UPDATE sources SET {', '.join(assignments)} WHERE id = ? AND workspace_id = ?",
            tuple(values),
        )
    except Exception as exc:
        if "UNIQUE constraint" in str(exc):
            raise HTTPException(409, "This source is already in the workspace") from exc
        raise
    after = dict(rows("SELECT * FROM sources WHERE id = ?", (source_id,))[0])
    # Source metadata is part of the normalized item contract. Reconcile all
    # previously collected items immediately so search and analysis do not
    # retain stale language/country/scope values after an edit.
    coverage = [value for value in (after.get("coverage_countries") or "").split(",") if value]
    item_scope = "international" if len(coverage) > 1 else ("country" if after.get("publisher_country") else None)
    execute(
        "UPDATE items SET language = ?, country = ?, geographic_scope = ? WHERE source_id = ? AND workspace_id = ?",
        (
            (after.get("languages") or "").split(",")[0] or None,
            after.get("publisher_country"),
            item_scope,
            source_id,
            workspace_id,
        ),
    )
    # FTS5 does not support a reliable UPDATE with a subquery on every SQLite
    # build. Replace only the affected rows through the same safe upsert path
    # used during ingestion.
    for item in rows(
        "SELECT id, title, summary, matched_topics, language, country, region "
        "FROM items WHERE source_id = ? AND workspace_id = ?",
        (source_id, workspace_id),
    ):
        execute(
            "INSERT OR REPLACE INTO item_search(rowid, title, summary, matched_topics, language, country, region) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (item["id"], item["title"], item["summary"], item["matched_topics"], item["language"], item["country"], item["region"]),
        )
    execute("INSERT INTO source_history(workspace_id, source_id, event_type, previous_url, details) VALUES (?, ?, 'updated', ?, ?)", (workspace_id, source_id, before.get("url"), json.dumps({"before": before, "after": after}, sort_keys=True, default=str)))
    return _source(after)


@app.delete("/api/workspaces/{workspace_id}/sources/{source_id}", status_code=204)
def delete_source(workspace_id: int, source_id: int) -> None:
    source_rows = rows("SELECT * FROM sources WHERE id = ? AND workspace_id = ?", (source_id, workspace_id))
    if not source_rows:
        raise HTTPException(404, "Source not found")
    source = dict(source_rows[0])
    execute("INSERT INTO source_history(workspace_id, source_id, event_type, previous_url, details) VALUES (?, ?, 'deleted', ?, ?)", (workspace_id, source_id, source.get("url"), source.get("name", "")))
    # Retain the source row so its history and provenance remain queryable.
    # The normal source list hides archived rows.
    execute("UPDATE sources SET deleted_at = CURRENT_TIMESTAMP WHERE id = ? AND workspace_id = ?", (source_id, workspace_id))


@app.get("/api/workspaces/{workspace_id}/sources", response_model=list[Source])
def list_sources(workspace_id: int) -> list[Source]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    return [
        _source(row)
        for row in rows(
            "SELECT * FROM sources WHERE workspace_id = ? AND deleted_at IS NULL ORDER BY id DESC", (workspace_id,)
        )
    ]


@app.get("/api/discover")
def discover_sources(url: str = Query(min_length=8, max_length=2048)) -> dict:
    if not url.startswith(("http://", "https://")):
        raise HTTPException(400, "Only HTTP and HTTPS URLs can be discovered")
    try:
        validate_public_http_url(url)
        feeds = discover_feeds(url)
    except OutboundURLPolicyError as exc:
        raise HTTPException(400, str(exc)) from exc
    except Exception as exc:
        raise HTTPException(502, f"Could not inspect source: {type(exc).__name__}") from exc
    return {"url": url, "feeds": feeds}


@app.get("/api/source-catalog")
def source_catalog() -> dict:
    """Return the inspectable, replaceable public-source catalog metadata."""
    return {**catalog_metadata(), "live_directories": directory_metadata()}


@app.get("/api/connectors")
def list_connector_specs() -> list[dict]:
    return [asdict(spec) for spec in connector_specs()]


@app.get("/api/discover/sources")
def discover_source_candidates(
    q: str = "",
    country: list[str] = Query(default=[]),
    language: list[str] = Query(default=[]),
    region: list[str] = Query(default=[]),
    kind: list[str] = Query(default=[]),
    modality: list[str] = Query(default=[]),
    family: list[str] = Query(default=[]),
    role: list[str] = Query(default=[]),
    limit: int = Query(20, ge=1, le=100),
) -> dict:
    return discover_catalog_sources(
        q,
        countries=country,
        languages=language,
        regions=region,
        kinds=kind,
        modalities=modality,
        families=family,
        roles=role,
        limit=limit,
    ).to_dict()


@app.get("/api/source-directory")
def source_directory(
    q: str = "",
    family: list[str] = Query(default=[]),
    registry: list[str] = Query(default=[]),
    limit: int = Query(50, ge=1, le=100),
) -> dict:
    """Search live public registries containing thousands of source records."""
    return search_directories(q, families=family, registries=registry, limit=limit)


@app.get("/api/discover/web")
def discover_web(
    q: str = Query(min_length=1, max_length=500),
    base_url: str = Query(min_length=8, max_length=2048),
    language: str | None = None,
    category: list[str] = Query(default=[]),
    page: int = Query(1, ge=1, le=100),
) -> dict:
    try:
        validate_public_http_url(base_url)
    except OutboundURLPolicyError as exc:
        raise HTTPException(400, str(exc)) from exc
    result = search_searxng(q, base_url=base_url, language=language, categories=category, page=page)
    return {
        "query": result.query, "endpoint": result.endpoint, "format": result.format,
        "page": result.page, "language": result.language, "categories": list(result.categories),
        "items": [item.__dict__ for item in result.items], "raw_payload": result.raw_payload,
    }


@app.get("/api/entities/wikidata")
def wikidata_entities(
    q: str = Query(min_length=1, max_length=200),
    language: str = Query("en", min_length=2, max_length=12),
    limit: int = Query(20, ge=1, le=100),
) -> list[dict]:
    return [entity.to_dict() for entity in search_wikidata(q, language=language, limit=limit)]


@app.get("/api/workspaces/{workspace_id}/sources/health")
def source_health(workspace_id: int) -> list[dict]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    return [dict(row) for row in rows(
        """
        SELECT id, name, url, kind, last_checked_at, last_success_at,
               last_error, consecutive_failures, next_attempt_at, refresh_interval_minutes
        FROM sources WHERE workspace_id = ? ORDER BY name
        """,
        (workspace_id,),
    )]


@app.post("/api/workspaces/{workspace_id}/ingest", response_model=IngestionResult)
def ingest_workspace(workspace_id: int, due_only: bool = False) -> IngestionResult:
    lock_token = _acquire_collection_lock(workspace_id)
    try:
        return _ingest_workspace_locked(workspace_id, due_only, lock_token)
    except Exception as exc:
        execute(
            """UPDATE ingestion_runs
               SET finished_at = ?, errors = ?
               WHERE id = (
                   SELECT id FROM ingestion_runs
                   WHERE workspace_id = ? AND finished_at IS NULL
                   ORDER BY id DESC LIMIT 1
               )""",
            (_now(), f"{type(exc).__name__}: {exc}"[:500], workspace_id),
        )
        raise
    finally:
        _release_collection_lock(workspace_id, lock_token)


def _ingest_workspace_locked(workspace_id: int, due_only: bool, lock_token: str) -> IngestionResult:
    workspace_rows = rows("SELECT * FROM workspaces WHERE id = ?", (workspace_id,))
    if not workspace_rows:
        raise HTTPException(404, "Workspace not found")

    workspace = workspace_rows[0]
    if due_only:
        source_rows = rows(
            "SELECT * FROM sources WHERE workspace_id = ? AND (next_attempt_at IS NULL OR next_attempt_at <= ?)",
            (workspace_id, _now()),
        )
    else:
        source_rows = rows("SELECT * FROM sources WHERE workspace_id = ?", (workspace_id,))
    run_id = execute("INSERT INTO ingestion_runs(workspace_id) VALUES (?)", (workspace_id,))
    inserted = 0
    fetched = 0
    errors: list[str] = []

    # Collection is deliberately concurrent: every selected source is an
    # independent input, not a failover chain. A failure from one source must
    # never prevent the other sources from being contacted in this run.
    checked_at = {source["id"]: _now() for source in source_rows}
    for source in source_rows:
        execute("UPDATE sources SET last_checked_at = ? WHERE id = ?", (checked_at[source["id"]], source["id"]))

    def collect(source):
        result = run_with_retries(
            lambda: collect_source(
                source,
                feed_fetcher=fetch_feed,
                gdelt_fetcher=fetch_gdelt_events,
                webpage_fetcher=fetch_webpage,
            ),
            RetryPolicy(max_attempts=max(1, int(os.getenv("SYNOPTIC_RETRY_ATTEMPTS", "2")))),
        )
        return result.items, result.etag, result.last_modified, result.raw_payload

    results = {}
    worker_count = max(1, min(len(source_rows), int(os.getenv("SYNOPTIC_SOURCE_CONCURRENCY", "8"))))
    started = time.perf_counter()
    with ThreadPoolExecutor(max_workers=worker_count) as pool:
        pending = {pool.submit(collect, source): source for source in source_rows}
        for future in as_completed(pending):
            source = pending[future]
            latency_ms = int((time.perf_counter() - started) * 1000)
            try:
                results[source["id"]] = ("ok", *future.result(), latency_ms)
            except Exception as exc:
                results[source["id"]] = ("error", exc, latency_ms)

    for source in source_rows:
        result = results[source["id"]]
        if result[0] == "error":
            exc = result[1]
            latency_ms = result[2]
            message = f"{source['name']}: {type(exc).__name__}: {exc}"
            errors.append(message[:500])
            with connect() as db:
                db.execute(
                    """INSERT INTO source_health_events
                       (workspace_id, source_id, ingestion_run_id, status, checked_at, latency_ms, items_fetched, error)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                    (workspace_id, source["id"], run_id, "failure", checked_at[source["id"]], latency_ms, 0, message[:500]),
                )
                db.execute(
                    """UPDATE sources
                       SET last_error = ?, consecutive_failures = consecutive_failures + 1,
                           next_attempt_at = ?
                       WHERE id = ?""",
                    (message[:500], _next_attempt(source), source["id"]),
                )
                db.execute(
                    """UPDATE scheduled_jobs SET last_run_at = ?, last_status = ?, next_run_at = ?
                       WHERE id = ?""",
                    (_now(), "failure", _next_attempt(source), f"source:{source['id']}"),
                )
            continue

        _, source_items, etag, last_modified, raw_payload, latency_ms = result
        fetched += len(source_items)
        raw_hash = __import__("hashlib").sha256(raw_payload.encode("utf-8")).hexdigest()
        with connect() as db:
            previous_raw = db.execute(
                "SELECT content_hash FROM raw_observations WHERE source_id = ? ORDER BY id DESC LIMIT 1",
                (source["id"],),
            ).fetchone()
            db.execute(
                """INSERT INTO source_health_events
                   (workspace_id, source_id, ingestion_run_id, status, checked_at, latency_ms, items_fetched, error)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                (workspace_id, source["id"], run_id, "success", checked_at[source["id"]], latency_ms, len(source_items), ""),
            )
            cursor = db.execute(
                """INSERT OR IGNORE INTO raw_observations
                   (workspace_id, source_id, ingestion_run_id, payload, content_hash)
                   VALUES (?, ?, ?, ?, ?)""",
                (workspace_id, source["id"], run_id, raw_payload, raw_hash),
            )
            if cursor.rowcount > 0:
                raw_observation_id = cursor.lastrowid
            else:
                raw_observation_id = db.execute(
                    "SELECT id FROM raw_observations WHERE source_id = ? AND content_hash = ?",
                    (source["id"], raw_hash),
                ).fetchone()[0]
            if previous_raw and previous_raw[0] != raw_hash:
                db.execute(
                    """INSERT INTO source_history
                       (workspace_id, source_id, event_type, previous_url, content_hash, details)
                       VALUES (?, ?, 'content_changed', ?, ?, ?)""",
                    (
                        workspace_id,
                        source["id"],
                        source["url"],
                        raw_hash,
                        json.dumps(
                            {
                                "previous_content_hash": previous_raw[0],
                                "current_content_hash": raw_hash,
                                "items_fetched": len(source_items),
                            },
                            sort_keys=True,
                        ),
                    ),
                )
            if etag is not None or last_modified is not None:
                db.execute(
                    "UPDATE sources SET etag = ?, last_modified = ? WHERE id = ?",
                    (etag, last_modified, source["id"]),
                )
            for item in source_items:
                matched = match_topics(
                    item.title, item.summary, workspace["topics"].split("\n")
                )
                if not matched and workspace["topics"].strip():
                    continue
                cursor = db.execute(
                    """
                    INSERT OR IGNORE INTO items
                    (workspace_id, source_id, title, url, summary, published_at,
                     content_hash, matched_topics, observation_type)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        workspace_id, source["id"], item.title, item.url, item.summary,
                        item.published_at, item.content_hash, "\n".join(matched),
                        "telemetry" if source["kind"] == "telemetry" else ("event" if source["kind"] in {"repository", "calendar", "webhook"} else "text"),
                    ),
                )
                item_row = db.execute(
                    "SELECT id FROM items WHERE workspace_id = ? AND content_hash = ?",
                    (workspace_id, item.content_hash),
                ).fetchone()
                if item_row is None:
                    continue
                item_id = item_row[0]
                is_new_item = cursor.rowcount > 0
                if is_new_item:
                    inserted += 1
                    source_languages = [value for value in (source["languages"] or "").split(",") if value]
                    item_language = source_languages[0] if source_languages else None
                    item_country = source["publisher_country"]
                    coverage = [value for value in (source["coverage_countries"] or "").split(",") if value]
                    item_scope = "international" if len(coverage) > 1 else ("country" if item_country else None)
                    db.execute(
                        "UPDATE items SET language = ?, country = ?, geographic_scope = ? WHERE id = ?",
                        (item_language, item_country, item_scope, item_id),
                    )
                    db.execute(
                        "INSERT OR REPLACE INTO item_search(rowid, title, summary, matched_topics, language, country, region) VALUES (?, ?, ?, ?, ?, ?, ?)",
                        (item_id, item.title, item.summary, "\n".join(matched), item_language, item_country, None),
                    )
                    _persist_parser_location(db, workspace_id, item_id, item)
                    _persist_extracted_locations(db, workspace_id, item_id, item.title, item.summary, item.url)
                db.execute(
                    """INSERT INTO provenance_records
                       (workspace_id, item_id, raw_observation_id, transformation)
                       VALUES (?, ?, ?, ?)""",
                    (workspace_id, item_id, raw_observation_id, "connector_normalisation_and_topic_matching"),
                )
            db.execute(
                """UPDATE sources
                   SET last_success_at = ?, last_error = NULL, consecutive_failures = 0,
                       next_attempt_at = ?
                   WHERE id = ?""",
                (checked_at[source["id"]], _next_attempt(source), source["id"]),
            )
            db.execute(
                """UPDATE scheduled_jobs SET last_run_at = ?, last_status = ?, next_run_at = ?
                   WHERE id = ?""",
                (_now(), "success", _next_attempt(source), f"source:{source['id']}"),
            )

    execute(
        """
        UPDATE ingestion_runs
        SET finished_at = ?, sources_seen = ?, items_fetched = ?,
            items_inserted = ?, errors = ?
        WHERE id = ?
        """,
        (_now(), len(source_rows), fetched, inserted, "\n".join(errors), run_id),
    )
    return IngestionResult(
        run_id=run_id,
        sources=len(source_rows),
        fetched=fetched,
        inserted=inserted,
        errors=errors,
    )


def _next_attempt(source) -> str:
    interval = int(source["refresh_interval_minutes"] or 60)
    return (datetime.now(timezone.utc) + timedelta(minutes=interval)).isoformat()


async def _scheduler_loop() -> None:
    interval = max(15, int(os.getenv("SYNOPTIC_SCHEDULER_SECONDS", "60")))
    while True:
        await asyncio.sleep(interval)
        due_workspaces = rows(
            """SELECT DISTINCT workspace_id FROM scheduled_jobs
               WHERE enabled = 1 AND (next_run_at IS NULL OR next_run_at <= ?)""",
            (_now(),),
        )
        for workspace in due_workspaces:
            try:
                await asyncio.to_thread(ingest_workspace, workspace["id"], True)
            except Exception:
                # Individual source failures are recorded by ingestion; a
                # locked or failed workspace must not stop other job queues.
                continue


@app.get("/api/workspaces/{workspace_id}/ingestion-runs")
def list_ingestion_runs(workspace_id: int, limit: int = Query(20, ge=1, le=100)) -> list[dict]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    return [dict(row) for row in rows(
        """
        SELECT * FROM ingestion_runs
        WHERE workspace_id = ? ORDER BY id DESC LIMIT ?
        """,
        (workspace_id, limit),
    )]


@app.get("/api/workspaces/{workspace_id}/scheduler/jobs")
def list_scheduler_jobs(workspace_id: int) -> list[dict]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    return [dict(row) for row in rows(
        "SELECT * FROM scheduled_jobs WHERE workspace_id = ? ORDER BY id", (workspace_id,)
    )]


@app.get("/api/workspaces/{workspace_id}/sources/{source_id}/health-history")
def source_health_history(workspace_id: int, source_id: int, limit: int = Query(50, ge=1, le=500)) -> list[dict]:
    if not rows("SELECT id FROM sources WHERE id = ? AND workspace_id = ?", (source_id, workspace_id)):
        raise HTTPException(404, "Source not found")
    return [dict(row) for row in rows(
        """SELECT * FROM source_health_events
           WHERE workspace_id = ? AND source_id = ? ORDER BY id DESC LIMIT ?""",
        (workspace_id, source_id, limit),
    )]


@app.get("/api/workspaces/{workspace_id}/sources/{source_id}/history")
def source_history(workspace_id: int, source_id: int, limit: int = Query(100, ge=1, le=500)) -> list[dict]:
    if not rows("SELECT id FROM sources WHERE id = ? AND workspace_id = ?", (source_id, workspace_id)):
        raise HTTPException(404, "Source not found")
    return [dict(row) for row in rows(
        "SELECT * FROM source_history WHERE workspace_id = ? AND source_id = ? ORDER BY occurred_at DESC, id DESC LIMIT ?",
        (workspace_id, source_id, limit),
    )]


@app.get("/api/workspaces/{workspace_id}/sources/{source_id}/staleness")
def source_staleness(workspace_id: int, source_id: int) -> dict:
    source_rows = rows(
        "SELECT * FROM sources WHERE id = ? AND workspace_id = ?",
        (source_id, workspace_id),
    )
    if not source_rows:
        raise HTTPException(404, "Source not found")
    source = source_rows[0]
    latest = rows(
        """SELECT content_hash, collected_at FROM raw_observations
           WHERE source_id = ? ORDER BY id DESC LIMIT 1""",
        (source_id,),
    )
    last_success = source["last_success_at"] or (latest[0]["collected_at"] if latest else None)
    if not last_success:
        return {"source_id": source_id, "stale": True, "reason": "never_collected", "age_seconds": None, "refresh_interval_seconds": source["refresh_interval_minutes"] * 60}
    try:
        collected = datetime.fromisoformat(str(last_success).replace("Z", "+00:00"))
        if collected.tzinfo is None:
            collected = collected.replace(tzinfo=timezone.utc)
        age_seconds = max(0, int((datetime.now(timezone.utc) - collected).total_seconds()))
    except ValueError:
        age_seconds = None
    refresh_interval_seconds = source["refresh_interval_minutes"] * 60
    return {
        "source_id": source_id,
        "stale": age_seconds is None or age_seconds > refresh_interval_seconds,
        "reason": "unparseable_timestamp" if age_seconds is None else ("refresh_due" if age_seconds > refresh_interval_seconds else "fresh"),
        "age_seconds": age_seconds,
        "refresh_interval_seconds": refresh_interval_seconds,
        "last_success_at": last_success,
        "content_hash": latest[0]["content_hash"] if latest else None,
    }


@app.post("/api/workspaces/{workspace_id}/sources/{source_id}/retry", response_model=IngestionResult)
def retry_source(workspace_id: int, source_id: int) -> IngestionResult:
    if not rows("SELECT id FROM sources WHERE id = ? AND workspace_id = ?", (source_id, workspace_id)):
        raise HTTPException(404, "Source not found")
    now = _now()
    execute("UPDATE sources SET next_attempt_at = ? WHERE id = ? AND workspace_id = ?", (now, source_id, workspace_id))
    execute("UPDATE scheduled_jobs SET next_run_at = ?, last_status = 'manual_retry' WHERE id = ?", (now, f"source:{source_id}"))
    return ingest_workspace(workspace_id, due_only=True)


@app.get("/api/workspaces/{workspace_id}/items", response_model=list[Item])
def list_items(
    workspace_id: int,
    limit: int = Query(100, ge=1, le=500),
    q: str | None = None,
    source_id: int | None = None,
    topic: str | None = None,
    language: str | None = None,
    country: str | None = None,
) -> list[Item]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")

    conditions = ["workspace_id = ?"]
    params: list = [workspace_id]
    if q:
        conditions.append("(title LIKE ? OR summary LIKE ?)")
        term = f"%{q}%"
        params.extend([term, term])
    if source_id is not None:
        conditions.append("source_id = ?")
        params.append(source_id)
    if topic:
        conditions.append("matched_topics LIKE ?")
        params.append(f"%{topic.lower()}%")
    if language:
        conditions.append("language = ?")
        params.append(language.lower())
    if country:
        conditions.append("country = ?")
        params.append(country)

    query = (
        "SELECT * FROM items WHERE " + " AND ".join(conditions)
        + " ORDER BY collected_at DESC LIMIT ?"
    )
    params.append(limit)
    return [_item(row) for row in rows(query, tuple(params))]


@app.post("/api/workspaces/{workspace_id}/analysis/rebuild")
def rebuild_deterministic_analysis(workspace_id: int) -> dict:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    item_rows = rows("SELECT * FROM items WHERE workspace_id = ? ORDER BY id", (workspace_id,))
    cluster_results = cluster_items([dict(row) for row in item_rows])
    with connect() as db:
        db.execute("DELETE FROM cluster_items WHERE cluster_id IN (SELECT id FROM clusters WHERE workspace_id = ?)", (workspace_id,))
        db.execute("DELETE FROM clusters WHERE workspace_id = ?", (workspace_id,))
        db.execute("DELETE FROM relationships WHERE workspace_id = ?", (workspace_id,))
        db.execute("DELETE FROM item_entities WHERE item_id IN (SELECT id FROM items WHERE workspace_id = ?)", (workspace_id,))
        db.execute("DELETE FROM entities WHERE workspace_id = ?", (workspace_id,))
        for cluster in cluster_results:
            if isinstance(cluster, dict):
                cluster_id = cluster["id"]
                cluster_reason = cluster["reason"]
                cluster_item_ids = list(cluster["item_ids"])
                cluster_links = []
                shared_tokens = list(cluster.get("shared_tokens", []))
            else:
                cluster_id = cluster.cluster_id
                cluster_reason = cluster.reason
                cluster_item_ids = list(cluster.item_ids)
                cluster_links = list(cluster.links)
                shared_tokens = sorted({token for link in cluster_links for token in link.shared_tokens})
            db.execute(
                "INSERT INTO clusters(id, workspace_id, reason, shared_tokens) VALUES (?, ?, ?, ?)",
                (cluster_id, workspace_id, cluster_reason, ",".join(shared_tokens)),
            )
            db.executemany("INSERT INTO cluster_items(cluster_id, item_id) VALUES (?, ?)", [(cluster_id, item_id) for item_id in cluster_item_ids])
        candidates, relation_candidates = [], []
        for item in item_rows:
            item_id = item["id"]
            text = f"{item['title']} {item['summary']}"
            found = extract_entities(text)
            candidates.extend({**entity, "item_id": item_id, "source_id": item["source_id"]} for entity in found)
            relation_candidates.extend(relationships_for_item(item_id, text))
            db.execute(
                "INSERT OR REPLACE INTO timeline_events(workspace_id, item_id, event_time, title, source_id) VALUES (?, ?, ?, ?, ?)",
                (workspace_id, item_id, item["published_at"] or item["collected_at"], item["title"], item["source_id"]),
            )
        normalized = normalize_entities(candidates)
        stable_to_db = {}
        for entity in normalized:
            db.execute(
                "INSERT OR IGNORE INTO entities(workspace_id, name, entity_type, confidence, canonical_name, aliases, stable_id) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (workspace_id, entity.canonical_name, entity.entity_type, entity.confidence, entity.canonical_name, json.dumps(entity.aliases), entity.entity_id),
            )
            row = db.execute("SELECT id FROM entities WHERE workspace_id = ? AND stable_id = ?", (workspace_id, entity.entity_id)).fetchone()
            if row:
                stable_to_db[entity.entity_id] = row[0]
                for item_id in entity.item_ids:
                    db.execute("INSERT OR IGNORE INTO item_entities(item_id, entity_id) VALUES (?, ?)", (int(item_id), row[0]))
        normalized_relationships = normalize_relationships(relation_candidates, normalized)
        for relation in normalized_relationships:
            left, right = stable_to_db.get(relation.left_entity_id), stable_to_db.get(relation.right_entity_id)
            if left and right:
                for item_id in relation.item_ids or [None]:
                    db.execute(
                        "INSERT OR IGNORE INTO relationships(workspace_id, left_entity_id, right_entity_id, relation, item_id, confidence) VALUES (?, ?, ?, ?, ?, ?)",
                        (workspace_id, left, right, relation.relation, int(item_id) if item_id else None, relation.confidence),
                    )
            db.execute(
                "INSERT OR REPLACE INTO timeline_events(workspace_id, item_id, event_time, title, source_id) VALUES (?, ?, ?, ?, ?)",
                (workspace_id, item_id, item["published_at"] or item["collected_at"], item["title"], item["source_id"]),
            )
    return {"workspace_id": workspace_id, "items": len(item_rows), "clusters": len(cluster_results)}


@app.get("/api/workspaces/{workspace_id}/clusters")
def list_clusters(workspace_id: int) -> list[dict]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    return [dict(row) for row in rows(
        """SELECT c.*, GROUP_CONCAT(ci.item_id) AS item_ids
           FROM clusters c LEFT JOIN cluster_items ci ON ci.cluster_id = c.id
           WHERE c.workspace_id = ? GROUP BY c.id ORDER BY c.created_at DESC""",
        (workspace_id,),
    )]


@app.get("/api/workspaces/{workspace_id}/incidents/suggestions")
def incident_suggestions(workspace_id: int) -> list[dict]:
    item_rows = rows("SELECT * FROM items WHERE workspace_id = ? ORDER BY id", (workspace_id,))
    if not item_rows:
        return []
    return [suggestion.to_dict() for suggestion in suggest_incidents([dict(row) for row in item_rows])]


@app.get("/api/workspaces/{workspace_id}/entities")
def list_entities(workspace_id: int) -> list[dict]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    return [dict(row) for row in rows(
        """SELECT e.*, COUNT(ie.item_id) AS observation_count
           FROM entities e LEFT JOIN item_entities ie ON ie.entity_id = e.id
           WHERE e.workspace_id = ? GROUP BY e.id ORDER BY observation_count DESC, e.name""",
        (workspace_id,),
    )]


@app.get("/api/workspaces/{workspace_id}/timeline")
def list_timeline(workspace_id: int, limit: int = Query(100, ge=1, le=500)) -> list[dict]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    return [dict(row) for row in rows(
        "SELECT * FROM timeline_events WHERE workspace_id = ? ORDER BY event_time DESC LIMIT ?",
        (workspace_id, limit),
    )]


@app.get("/api/workspaces/{workspace_id}/search", response_model=list[Item])
def search_items(
    workspace_id: int,
    q: str = Query(min_length=1, max_length=500),
    limit: int = Query(50, ge=1, le=200),
    language: str | None = None,
    country: str | None = None,
    source_id: int | None = None,
    after: str | None = None,
    before: str | None = None,
    modality: str | None = None,
    observation_type: str | None = None,
    has_evidence: bool | None = None,
    confidence_min: float | None = Query(default=None, ge=0, le=1),
    entity_id: int | None = None,
    latitude: float | None = None,
    longitude: float | None = None,
    radius_km: float | None = Query(default=None, ge=0, le=500),
) -> list[Item]:
    # ``search_items`` is reused by command and research routes as a normal
    # Python function, where FastAPI defaults remain Query objects.
    if not isinstance(confidence_min, (int, float)):
        confidence_min = None
    if not isinstance(latitude, (int, float)):
        latitude = None
    if not isinstance(longitude, (int, float)):
        longitude = None
    if not isinstance(radius_km, (int, float)):
        radius_km = None
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    raw_query = str(q).strip()
    # Preserve explicit quoted phrases and OR expressions; plain terms remain
    # an AND query for predictable bounded search.
    if '"' in raw_query or re.search(r"\sOR\s", raw_query, re.I):
        fts_query = raw_query
    else:
        terms = [term for term in re.findall(r"[^\s]+", raw_query) if term]
        fts_query = " AND ".join('"' + term.replace('"', '""') + '"' for term in terms)
    filters = ["i.workspace_id = ?", "item_search MATCH ?"]
    params: list = [workspace_id, fts_query]
    if language:
        filters.append("i.language = ?")
        params.append(language.lower())
    if country:
        filters.append("i.country = ?")
        params.append(country)
    if source_id is not None:
        filters.append("i.source_id = ?")
        params.append(source_id)
    if after:
        filters.append("COALESCE(i.published_at, i.collected_at) >= ?")
        params.append(after)
    if before:
        filters.append("COALESCE(i.published_at, i.collected_at) <= ?")
        params.append(before)
    if modality:
        filters.append("EXISTS (SELECT 1 FROM sources s WHERE s.id = i.source_id AND s.modality = ?)")
        params.append(modality)
    if observation_type:
        filters.append("i.observation_type = ?")
        params.append(observation_type)
    if has_evidence is True:
        filters.append("EXISTS (SELECT 1 FROM evidence_fragments ef WHERE ef.item_id = i.id)")
    elif has_evidence is False:
        filters.append("NOT EXISTS (SELECT 1 FROM evidence_fragments ef WHERE ef.item_id = i.id)")
    if confidence_min is not None:
        filters.append("EXISTS (SELECT 1 FROM evidence_fragments ef WHERE ef.item_id = i.id AND ef.confidence >= ?)")
        params.append(confidence_min)
    if entity_id is not None:
        filters.append("EXISTS (SELECT 1 FROM item_entities ie WHERE ie.item_id = i.id AND ie.entity_id = ?)")
        params.append(entity_id)
    if latitude is not None or longitude is not None or radius_km is not None:
        if latitude is None or longitude is None or radius_km is None:
            raise HTTPException(400, "latitude, longitude, and radius_km must be supplied together")
        filters.append(
            "EXISTS (SELECT 1 FROM item_locations il JOIN locations l ON l.id = il.location_id "
            "WHERE il.item_id = i.id AND l.latitude IS NOT NULL AND l.longitude IS NOT NULL "
            "AND ((l.latitude - ?) * (l.latitude - ?) + (l.longitude - ?) * (l.longitude - ?)) <= ? * ? )"
        )
        params.extend([latitude, latitude, longitude, longitude, radius_km / 111.0, radius_km / 111.0])
    params.append(limit)
    try:
        result_rows = rows(
            "SELECT i.* FROM items i JOIN item_search ON item_search.rowid = i.id WHERE "
            + " AND ".join(filters) + " ORDER BY rank LIMIT ?", tuple(params)
        )
    except sqlite3.OperationalError as exc:
        message = str(exc).lower()
        if "fts5" not in message and "syntax error" not in message:
            raise HTTPException(503, "Search index is unavailable") from exc
        result_rows = rows(
            "SELECT * FROM items WHERE workspace_id = ? AND (title LIKE ? OR summary LIKE ?) ORDER BY collected_at DESC LIMIT ?",
            (workspace_id, f"%{q}%", f"%{q}%", limit),
        )
    return [_item(row) for row in result_rows]


@app.get("/api/workspaces/{workspace_id}/analysis/time-series")
def time_series(workspace_id: int, bucket: str = Query("day", pattern="^(hour|day|week|month)$"), limit: int = Query(366, ge=1, le=2_000)) -> list[dict]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    formats = {"hour": "%Y-%m-%dT%H", "day": "%Y-%m-%d", "week": "%Y-W%W", "month": "%Y-%m"}
    date_format = formats[bucket]
    raw = [dict(row) for row in rows(
        f"""SELECT strftime('{date_format}', COALESCE(published_at, collected_at)) AS bucket,
                   COUNT(*) AS observations, COUNT(DISTINCT source_id) AS sources,
                   COUNT(DISTINCT country) AS countries
            FROM items WHERE workspace_id = ? GROUP BY bucket
            ORDER BY bucket DESC LIMIT ?""", (workspace_id, limit)
    )]
    raw.reverse()
    previous = None
    for point in raw:
        current = int(point["observations"] or 0)
        point["delta"] = current - (previous if previous is not None else 0)
        point["change_percent"] = None if not previous else round((point["delta"] / previous) * 100, 2)
        point["change_point"] = bool(previous and (current >= previous * 2 or current <= previous / 2))
        previous = current
    return list(reversed(raw))


@app.get("/api/workspaces/{workspace_id}/analysis/source-comparison")
def source_comparison(workspace_id: int) -> list[dict]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    return [dict(row) for row in rows(
        """SELECT s.id AS source_id, s.name, s.modality, s.source_family,
                  s.publisher_country, COUNT(i.id) AS observations,
                  COUNT(DISTINCT i.country) AS countries,
                  MAX(COALESCE(i.published_at, i.collected_at)) AS latest_observation,
                  SUM(CASE WHEN EXISTS (SELECT 1 FROM evidence_fragments ef WHERE ef.item_id = i.id) THEN 1 ELSE 0 END) AS evidenced_observations
           FROM sources s LEFT JOIN items i ON i.source_id = s.id
           WHERE s.workspace_id = ? GROUP BY s.id ORDER BY observations DESC, s.name""", (workspace_id,)
    )]


@app.get("/api/workspaces/{workspace_id}/coverage")
def coverage_metrics(workspace_id: int) -> dict:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    def grouped(column: str) -> list[dict]:
        return [dict(row) for row in rows(
            f"""SELECT COALESCE({column}, 'unknown') AS value, COUNT(*) AS items
                FROM items WHERE workspace_id = ? GROUP BY {column} ORDER BY items DESC""",
            (workspace_id,),
        )]
    return {
        "sources": grouped("source_id"),
        "countries": grouped("country"),
        "languages": grouped("language"),
        "regions": grouped("region"),
        "source_categories": [dict(row) for row in rows(
            """SELECT COALESCE(s.source_category, 'unknown') AS value, COUNT(i.id) AS items
               FROM sources s LEFT JOIN items i ON i.source_id = s.id
               WHERE s.workspace_id = ? GROUP BY s.source_category ORDER BY items DESC""",
            (workspace_id,),
        )],
    }


@app.post("/api/workspaces/{workspace_id}/evidence", status_code=201)
def create_evidence(workspace_id: int, payload: EvidenceCreate) -> dict:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    if not rows("SELECT id FROM items WHERE id = ? AND workspace_id = ?", (payload.item_id, workspace_id)):
        raise HTTPException(404, "Item not found in workspace")
    execute(
        """INSERT OR IGNORE INTO evidence_fragments(
           workspace_id, item_id, quote, locator, evidence_type, locator_type,
           source_url, page, timestamp_start, timestamp_end, transformation, confidence,
           evidence_role, origin, model_name, created_by, parent_evidence_id)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (workspace_id, payload.item_id, payload.quote, payload.locator, payload.evidence_type,
         payload.locator_type, str(payload.source_url) if payload.source_url else None,
         payload.page, payload.timestamp_start, payload.timestamp_end,
         payload.transformation, payload.confidence, payload.evidence_role, payload.origin,
         payload.model_name, payload.created_by, payload.parent_evidence_id),
    )
    return dict(rows(
        "SELECT * FROM evidence_fragments WHERE workspace_id = ? AND item_id = ? AND quote = ? AND locator = ?",
        (workspace_id, payload.item_id, payload.quote, payload.locator),
    )[0])


@app.get("/api/workspaces/{workspace_id}/evidence")
def list_evidence(workspace_id: int, item_id: int | None = None) -> list[dict]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    query = "SELECT * FROM evidence_fragments WHERE workspace_id = ?"
    params: list = [workspace_id]
    if item_id is not None:
        query += " AND item_id = ?"
        params.append(item_id)
    query += " ORDER BY id DESC"
    return [dict(row) for row in rows(query, tuple(params))]


@app.post("/api/workspaces/{workspace_id}/evidence/{evidence_id}/location", status_code=201)
def create_evidence_location(workspace_id: int, evidence_id: int, payload: dict) -> dict:
    if not rows("SELECT id FROM evidence_fragments WHERE id = ? AND workspace_id = ?", (evidence_id, workspace_id)):
        raise HTTPException(404, "Evidence fragment not found in workspace")
    locator_type = str(payload.pop("locator_type", "document_range"))
    try:
        with connect() as db:
            return service_create_evidence_location(db, evidence_id, locator_type, **payload).to_dict()
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc


@app.get("/api/workspaces/{workspace_id}/evidence/{evidence_id}/location")
def get_evidence_location(workspace_id: int, evidence_id: int) -> dict:
    if not rows("SELECT id FROM evidence_fragments WHERE id = ? AND workspace_id = ?", (evidence_id, workspace_id)):
        raise HTTPException(404, "Evidence fragment not found in workspace")
    with connect() as db:
        location = service_get_evidence_location(db, evidence_id)
        if location is None:
            raise HTTPException(404, "Evidence location not found")
        return location.to_dict()


@app.get("/api/workspaces/{workspace_id}/evidence/{evidence_id}/locations")
def list_evidence_locations(workspace_id: int, evidence_id: int) -> list[dict]:
    if not rows("SELECT id FROM evidence_fragments WHERE id = ? AND workspace_id = ?", (evidence_id, workspace_id)):
        raise HTTPException(404, "Evidence fragment not found in workspace")
    with connect() as db:
        return [location.to_dict() for location in service_list_evidence_locations(db, evidence_id)]


@app.post("/api/workspaces/{workspace_id}/claims", status_code=201)
def create_claim(workspace_id: int, payload: ClaimCreate) -> dict:
    try:
        with connect() as db:
            claim = service_create_claim(db, workspace_id, payload.statement, status=payload.status, origin=payload.origin, confidence=payload.confidence, notes=payload.notes)
            for evidence_id in payload.evidence_ids:
                stance = payload.evidence_stances.get(str(evidence_id), payload.evidence_stances.get(evidence_id, "support"))
                link_claim_evidence(db, claim.id, evidence_id, stance)
            claim = service_get_claim(db, claim.id)
            return {**claim.to_dict(), "evidence": service_claim_evidence(db, claim.id)}
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc


@app.get("/api/workspaces/{workspace_id}/claims")
def list_claims(workspace_id: int, status: str | None = None) -> list[dict]:
    with connect() as db:
        result = service_list_claims(db, workspace_id)
        return [{**claim.to_dict(), "evidence": service_claim_evidence(db, claim.id)} for claim in result if status is None or claim.status == status]


@app.post("/api/workspaces/{workspace_id}/annotations", status_code=201)
def create_annotation(workspace_id: int, payload: AnnotationCreate) -> dict:
    try:
        with connect() as db:
            return service_add_annotation(db, workspace_id, payload.target_type, payload.target_id, payload.body, annotation_type=payload.annotation_type)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc


@app.get("/api/workspaces/{workspace_id}/annotations")
def list_annotations(workspace_id: int, item_id: int | None = None) -> list[dict]:
    with connect() as db:
        return service_list_annotations(db, workspace_id, target_type="item", target_id=item_id) if item_id is not None else service_list_annotations(db, workspace_id)


@app.get("/api/workspaces/{workspace_id}/verification")
def verification_workspace(workspace_id: int, claim_id: int | None = None) -> dict:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    with connect() as db:
        claims = service_list_claims(db, workspace_id)
        if claim_id is not None:
            claims = [claim for claim in claims if claim.id == claim_id]
        return {
            "claims": [{**claim.to_dict(), "evidence": service_claim_evidence(db, claim.id)} for claim in claims],
            "evidence": [dict(row) for row in db.execute("SELECT * FROM evidence_fragments WHERE workspace_id = ? ORDER BY id DESC", (workspace_id,))],
            "annotations": service_list_annotations(db, workspace_id),
            "policy": "Statuses summarize explicit evidence links; Synoptic does not assert truth from source count alone.",
        }


@app.get("/api/workspaces/{workspace_id}/graph")
def workspace_graph(workspace_id: int) -> dict:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    entities = [dict(row) for row in rows("SELECT * FROM entities WHERE workspace_id = ? ORDER BY name", (workspace_id,))]
    relationships = [dict(row) for row in rows(
        """SELECT r.*, l.name AS left_name, rgt.name AS right_name
           FROM relationships r JOIN entities l ON l.id = r.left_entity_id
           JOIN entities rgt ON rgt.id = r.right_entity_id
           WHERE r.workspace_id = ? ORDER BY r.id""", (workspace_id,)
    )]
    return {"entities": entities, "relationships": relationships}


WORKFLOW_TYPES = {"follow", "research", "incident", "field", "idea"}


def _workflow_or_400(operation, *args):
    try:
        with connect() as db:
            return operation(db, *args)
    except ValueError as exc:
        message = str(exc)
        raise HTTPException(404 if "not found" in message else 400, message) from exc


# These explicit routes must be registered before the generic workflow routes
# below.  Otherwise FastAPI treats a literal segment such as ``commands`` or
# ``sources.opml`` as a workflow type and never reaches the real endpoint.
@app.get("/api/workspaces/{workspace_id}/research/packet")
def research_packet_route(workspace_id: int, q: str = Query(min_length=1, max_length=500), limit: int = Query(10, ge=1, le=25)) -> dict:
    return research_packet(workspace_id, q, limit)


@app.post("/api/workspaces/{workspace_id}/commands")
def execute_command_route(workspace_id: int, payload: CommandRequest) -> dict:
    return execute_command(workspace_id, payload)


@app.get("/api/workspaces/{workspace_id}/command-audit")
def command_audit_route(workspace_id: int, limit: int = Query(100, ge=1, le=500)) -> list[dict]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    return [dict(row) for row in rows(
        "SELECT id, session_id, event_type, intent, command_text, outcome, details_json, created_at "
        "FROM command_audit_events WHERE workspace_id = ? ORDER BY id DESC LIMIT ?", (workspace_id, limit)
    )]


@app.get("/api/workspaces/{workspace_id}/export")
def export_workspace_route(workspace_id: int) -> JSONResponse:
    return export_workspace(workspace_id)


@app.get("/api/workspaces/{workspace_id}/sources.opml")
def export_opml_route(workspace_id: int) -> Response:
    return export_opml(workspace_id)


@app.post("/api/workspaces/{workspace_id}/geospatial/locations", status_code=201)
def create_workspace_location_route(workspace_id: int, payload: dict) -> dict:
    return create_workspace_location(workspace_id, payload)


@app.post("/api/workspaces/{workspace_id}/geospatial/items/{item_id}/link", status_code=201)
def link_item_location_route(workspace_id: int, item_id: int, payload: dict) -> dict:
    return link_item_location(workspace_id, item_id, payload)


@app.get("/api/workspaces/{workspace_id}/map/markers")
def map_markers_route(workspace_id: int) -> list[dict]:
    return map_markers(workspace_id)


@app.get("/api/workspaces/{workspace_id}/area-awareness")
def area_awareness_route(workspace_id: int, latitude: float, longitude: float, radius_km: float = Query(25, ge=0, le=500)) -> dict:
    return area_awareness(workspace_id, latitude, longitude, radius_km)


@app.post("/api/workspaces/{workspace_id}/route-awareness")
def route_awareness_route(workspace_id: int, payload: dict) -> dict:
    return route_awareness(workspace_id, payload)


def _route_findings(workspace_id: int, waypoints: list[list[float]], radius_km: float) -> list[dict]:
    markers = map_markers(workspace_id)
    findings = []
    for marker in markers:
        distances = [haversine_km(point, (marker["latitude"], marker["longitude"])) for point in waypoints]
        if distances and min(distances) <= radius_km:
            findings.append({**marker, "distance_km": round(min(distances), 3)})
    return sorted(findings, key=lambda item: item["distance_km"])


def _store_route_updates(workspace_id: int, route_id: int, findings: list[dict]) -> None:
    for finding in findings:
        execute(
            "INSERT INTO route_updates(workspace_id, route_id, update_type, severity, summary, item_id, distance_km, observed_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (
                workspace_id,
                route_id,
                "source_observation",
                finding.get("severity", "unknown"),
                f"Source-backed observation near route: {finding.get('label', 'Unnamed location')}",
                finding.get("item_id"),
                finding.get("distance_km"),
                finding.get("observed_at"),
            ),
        )


@app.post("/api/workspaces/{workspace_id}/routes/plan", status_code=201)
def plan_route(workspace_id: int, payload: dict) -> dict:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    try:
        waypoints = normalize_waypoints(payload.get("waypoints"))
        route = fetch_route(
            waypoints,
            profile=str(payload.get("profile", "driving")),
            alternatives=bool(payload.get("alternatives", True)),
        )
    except RoutingError as exc:
        raise HTTPException(503, str(exc)) from exc
    radius_km = float(payload.get("radius_km", 5))
    if radius_km < 0 or radius_km > 500:
        raise HTTPException(400, "radius_km must be between 0 and 500")
    route_points = [[point["latitude"], point["longitude"]] for point in route["waypoints"]]
    geometry = route["routes"][0].get("geometry", {}).get("coordinates", [])
    if geometry:
        route_points = [[float(point[1]), float(point[0])] for point in geometry if len(point) >= 2]
    findings = _route_findings(workspace_id, route_points, radius_km)
    route_id = execute(
        "INSERT INTO planned_routes(workspace_id, name, profile, waypoints, route_json, last_refreshed_at) VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP)",
        (workspace_id, str(payload.get("name", "Untitled route"))[:160], route["profile"], json.dumps(route["waypoints"]), json.dumps(route, ensure_ascii=False)),
    )
    _store_route_updates(workspace_id, route_id, findings)
    stored = dict(rows("SELECT * FROM planned_routes WHERE id = ?", (route_id,))[0])
    stored["route"] = route
    stored["awareness"] = {"radius_km": radius_km, "findings": findings}
    return stored


@app.get("/api/workspaces/{workspace_id}/routes")
def list_planned_routes(workspace_id: int) -> list[dict]:
    result = []
    for row in rows("SELECT * FROM planned_routes WHERE workspace_id = ? AND status != 'archived' ORDER BY updated_at DESC, id DESC", (workspace_id,)):
        item = dict(row)
        item["route"] = json.loads(item.pop("route_json", "{}"))
        item["waypoints"] = json.loads(item["waypoints"])
        result.append(item)
    return result


@app.get("/api/workspaces/{workspace_id}/routes/{route_id}")
def get_planned_route(workspace_id: int, route_id: int) -> dict:
    found = rows("SELECT * FROM planned_routes WHERE id = ? AND workspace_id = ?", (route_id, workspace_id))
    if not found:
        raise HTTPException(404, "Route not found")
    item = dict(found[0])
    item["route"] = json.loads(item.pop("route_json", "{}"))
    item["waypoints"] = json.loads(item["waypoints"])
    item["updates"] = [dict(row) for row in rows("SELECT * FROM route_updates WHERE route_id = ? ORDER BY created_at DESC, id DESC", (route_id,))]
    return item


@app.post("/api/workspaces/{workspace_id}/routes/{route_id}/refresh")
def refresh_planned_route(workspace_id: int, route_id: int) -> dict:
    found = rows("SELECT * FROM planned_routes WHERE id = ? AND workspace_id = ?", (route_id, workspace_id))
    if not found:
        raise HTTPException(404, "Route not found")
    stored = found[0]
    try:
        route = fetch_route(json.loads(stored["waypoints"]), profile=stored["profile"], alternatives=True)
    except RoutingError as exc:
        raise HTTPException(503, str(exc)) from exc
    execute("UPDATE planned_routes SET route_json = ?, last_refreshed_at = CURRENT_TIMESTAMP, updated_at = CURRENT_TIMESTAMP WHERE id = ? AND workspace_id = ?", (json.dumps(route, ensure_ascii=False), route_id, workspace_id))
    geometry = route["routes"][0].get("geometry", {}).get("coordinates", [])
    route_points = [[float(point[1]), float(point[0])] for point in geometry if len(point) >= 2] or [[point["latitude"], point["longitude"]] for point in route["waypoints"]]
    findings = _route_findings(workspace_id, route_points, 5)
    _store_route_updates(workspace_id, route_id, findings)
    return {"route_id": route_id, "route": route, "awareness": {"radius_km": 5, "findings": findings}, "refreshed": True}


@app.get("/api/workspaces/{workspace_id}/routes/{route_id}/awareness")
def planned_route_awareness(workspace_id: int, route_id: int, radius_km: float = Query(5, ge=0, le=500)) -> dict:
    found = rows("SELECT * FROM planned_routes WHERE id = ? AND workspace_id = ?", (route_id, workspace_id))
    if not found:
        raise HTTPException(404, "Route not found")
    route = json.loads(found[0]["route_json"] or "{}")
    geometry = (route.get("routes") or [{}])[0].get("geometry", {}).get("coordinates", [])
    waypoints = [[float(point[1]), float(point[0])] for point in geometry if len(point) >= 2]
    if not waypoints:
        waypoints = [[point["latitude"], point["longitude"]] for point in json.loads(found[0]["waypoints"])]
    findings = _route_findings(workspace_id, waypoints, radius_km)
    _store_route_updates(workspace_id, route_id, findings)
    return {"route_id": route_id, "radius_km": radius_km, "findings": findings, "last_refreshed_at": found[0]["last_refreshed_at"]}


@app.post("/api/workspaces/{workspace_id}/webhooks/{source_id}", status_code=201)
def receive_webhook(workspace_id: int, source_id: int, payload: dict, event_name: str | None = None) -> dict:
    source_rows = rows("SELECT * FROM sources WHERE id = ? AND workspace_id = ?", (source_id, workspace_id))
    if not source_rows:
        raise HTTPException(404, "Webhook source not found")
    item = normalize_webhook(payload, source_url=source_rows[0]["url"], event_name=event_name)
    with connect() as db:
        cursor = db.execute("INSERT OR IGNORE INTO items(workspace_id, source_id, title, url, summary, published_at, content_hash, matched_topics, observation_type) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'event')", (workspace_id, source_id, item.title, item.url, item.summary, item.published_at, item.content_hash, ""))
        item_id = db.execute("SELECT id FROM items WHERE workspace_id = ? AND content_hash = ?", (workspace_id, item.content_hash)).fetchone()[0]
        db.execute("INSERT OR REPLACE INTO item_search(rowid, title, summary, matched_topics, language, country, region) VALUES (?, ?, ?, '', NULL, NULL, NULL)", (item_id, item.title, item.summary))
    return {"item_id": item_id, "created": bool(cursor.rowcount > 0), "title": item.title}


@app.post("/api/media/keyframes")
def media_keyframes(payload: dict) -> list[dict]:
    try:
        return extract_keyframes(payload["path"], interval_seconds=int(payload.get("interval_seconds", 30)), limit=int(payload.get("limit", 20)))
    except (KeyError, ValueError, OSError, MediaToolError) as exc:
        raise HTTPException(400, str(exc)) from exc


@app.post("/api/media/transcribe")
def media_transcribe(payload: dict) -> dict:
    try:
        return transcribe_audio(payload["path"], model_name=str(payload.get("model", "small")))
    except (KeyError, ValueError, OSError, MediaToolError) as exc:
        raise HTTPException(400, str(exc)) from exc


@app.post("/api/evidence/image-region")
def image_region(payload: dict) -> dict:
    try:
        return image_region_evidence(text=str(payload["text"]), region=payload["region"], source=str(payload["source"]), confidence=float(payload.get("confidence", 1.0)))
    except (KeyError, ValueError, TypeError) as exc:
        raise HTTPException(400, str(exc)) from exc


@app.patch("/api/workspaces/{workspace_id}/{workflow_type}/{workflow_id}")
def update_workflow_status(workspace_id: int, workflow_type: str, workflow_id: int, payload: dict) -> dict:
    if workflow_type not in WORKFLOW_TYPES:
        raise HTTPException(404, "Unknown workflow type")
    try:
        with connect() as db:
            return set_workflow_status(db, workspace_id, workflow_type, workflow_id, str(payload.get("status", "")))
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc


@app.post("/api/workspaces/{workspace_id}/follow/{follow_id}/rules", status_code=201)
def create_follow_rule(workspace_id: int, follow_id: int, payload: dict) -> dict:
    include = payload.get("include_terms", payload.get("keywords", [])) or []
    exclude = payload.get("exclude_terms", []) or []
    if not isinstance(include, list) or not isinstance(exclude, list):
        raise HTTPException(400, "include_terms and exclude_terms must be lists")
    if not rows("SELECT id FROM follows WHERE id = ? AND workspace_id = ?", (follow_id, workspace_id)):
        raise HTTPException(404, "Follow not found")
    execute("INSERT OR REPLACE INTO follow_rules(workspace_id, follow_id, include_terms, exclude_terms, alert_policy, retention_days, enabled) VALUES (?, ?, ?, ?, ?, ?, ?)", (workspace_id, follow_id, json.dumps(include), json.dumps(exclude), json.dumps(payload.get("alert_policy", {})), payload.get("retention_days"), int(payload.get("enabled", True))))
    return dict(rows("SELECT * FROM follow_rules WHERE follow_id = ?", (follow_id,))[0])


@app.post("/api/workspaces/{workspace_id}/follow/{follow_id}/evaluate")
def evaluate_follow_api(workspace_id: int, follow_id: int) -> dict:
    try:
        with connect() as db:
            return {"alerts": evaluate_follow(db, workspace_id, follow_id)}
    except ValueError as exc:
        raise HTTPException(404, str(exc)) from exc


@app.get("/api/workspaces/{workspace_id}/alerts")
def list_workflow_alerts(workspace_id: int, status: str = "new") -> list[dict]:
    return [dict(row) for row in rows("SELECT * FROM workflow_alerts WHERE workspace_id = ? AND status = ? ORDER BY created_at DESC", (workspace_id, status))]


@app.post("/api/workspaces/{workspace_id}/alerts/{alert_id}/acknowledge")
def acknowledge_alert(workspace_id: int, alert_id: int) -> dict:
    execute("UPDATE workflow_alerts SET status = 'acknowledged', acknowledged_at = CURRENT_TIMESTAMP WHERE id = ? AND workspace_id = ?", (alert_id, workspace_id))
    found = rows("SELECT * FROM workflow_alerts WHERE id = ? AND workspace_id = ?", (alert_id, workspace_id))
    if not found: raise HTTPException(404, "Alert not found")
    return dict(found[0])


@app.post("/api/workspaces/{workspace_id}/research/{research_id}/hypotheses", status_code=201)
def create_hypothesis(workspace_id: int, research_id: int, payload: dict) -> dict:
    if not rows("SELECT id FROM research_projects WHERE id = ? AND workspace_id = ?", (research_id, workspace_id)):
        raise HTTPException(404, "Research project not found")
    if not str(payload.get("statement", "")).strip(): raise HTTPException(400, "statement is required")
    hypothesis_id = execute("INSERT INTO research_hypotheses(workspace_id, research_id, statement, status, confidence, notes) VALUES (?, ?, ?, ?, ?, ?)", (workspace_id, research_id, payload["statement"].strip(), payload.get("status", "open"), payload.get("confidence"), payload.get("notes", "")))
    return dict(rows("SELECT * FROM research_hypotheses WHERE id = ?", (hypothesis_id,))[0])


@app.get("/api/workspaces/{workspace_id}/research/{research_id}/hypotheses")
def list_hypotheses(workspace_id: int, research_id: int) -> list[dict]:
    return [dict(row) for row in rows("SELECT * FROM research_hypotheses WHERE workspace_id = ? AND research_id = ? ORDER BY id DESC", (workspace_id, research_id))]


@app.post("/api/workspaces/{workspace_id}/incident/{incident_id}/events", status_code=201)
def create_incident_event(workspace_id: int, incident_id: int, payload: dict) -> dict:
    if not rows("SELECT id FROM incidents WHERE id = ? AND workspace_id = ?", (incident_id, workspace_id)):
        raise HTTPException(404, "Incident not found")
    summary = str(payload.get("summary", "")).strip()
    if not summary: raise HTTPException(400, "summary is required")
    event_id = execute("INSERT INTO incident_events(workspace_id, incident_id, item_id, event_time, event_type, summary, source_id) VALUES (?, ?, ?, ?, ?, ?, ?)", (workspace_id, incident_id, payload.get("item_id"), payload.get("event_time"), payload.get("event_type", "observation"), summary, payload.get("source_id")))
    return dict(rows("SELECT * FROM incident_events WHERE id = ?", (event_id,))[0])


@app.get("/api/workspaces/{workspace_id}/incident/{incident_id}/chronology")
def incident_chronology(workspace_id: int, incident_id: int) -> list[dict]:
    return [dict(row) for row in rows("SELECT * FROM incident_events WHERE workspace_id = ? AND incident_id = ? ORDER BY COALESCE(event_time, created_at), id", (workspace_id, incident_id))]


@app.post("/api/workspaces/{workspace_id}/field/{field_id}/reports", status_code=201)
def create_field_report(workspace_id: int, field_id: int, payload: dict) -> dict:
    if not rows("SELECT id FROM field_tracks WHERE id = ? AND workspace_id = ?", (field_id, workspace_id)):
        raise HTTPException(404, "Field track not found")
    title = str(payload.get("title", "")).strip()
    if not title: raise HTTPException(400, "title is required")
    report_id = execute("INSERT INTO field_reports(workspace_id, field_id, title, body, latitude, longitude, observed_at, status, evidence_id) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", (workspace_id, field_id, title, payload.get("body", ""), payload.get("latitude"), payload.get("longitude"), payload.get("observed_at"), payload.get("status", "queued"), payload.get("evidence_id")))
    return dict(rows("SELECT * FROM field_reports WHERE id = ?", (report_id,))[0])


@app.get("/api/workspaces/{workspace_id}/field/{field_id}/reports")
def list_field_reports(workspace_id: int, field_id: int) -> list[dict]:
    return [dict(row) for row in rows("SELECT * FROM field_reports WHERE workspace_id = ? AND field_id = ? ORDER BY created_at DESC", (workspace_id, field_id))]


@app.post("/api/workspaces/{workspace_id}/offline/queue", status_code=201)
def queue_offline_operation(workspace_id: int, payload: dict) -> dict:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)): raise HTTPException(404, "Workspace not found")
    operation = str(payload.get("operation", "")).strip()
    if not operation: raise HTTPException(400, "operation is required")
    queue_id = execute("INSERT INTO offline_queue(workspace_id, operation, payload) VALUES (?, ?, ?)", (workspace_id, operation, json.dumps(payload.get("payload", {}), ensure_ascii=False)))
    return dict(rows("SELECT * FROM offline_queue WHERE id = ?", (queue_id,))[0])


@app.get("/api/workspaces/{workspace_id}/offline/queue")
def list_offline_operations(workspace_id: int, status: str = "queued") -> list[dict]:
    return [dict(row) for row in rows("SELECT * FROM offline_queue WHERE workspace_id = ? AND status = ? ORDER BY id", (workspace_id, status))]


@app.post("/api/workspaces/{workspace_id}/items/{item_id}/relations", status_code=201)
def create_item_relation(workspace_id: int, item_id: int, payload: dict) -> dict:
    related_id = int(payload.get("related_item_id", 0))
    relation_type = str(payload.get("relation_type", "supersedes")).strip()
    if not rows("SELECT id FROM items WHERE id = ? AND workspace_id = ?", (item_id, workspace_id)) or not rows("SELECT id FROM items WHERE id = ? AND workspace_id = ?", (related_id, workspace_id)):
        raise HTTPException(404, "Both items must belong to the workspace")
    if item_id == related_id:
        raise HTTPException(400, "An item cannot relate to itself")
    execute("INSERT OR IGNORE INTO item_relations(workspace_id, item_id, related_item_id, relation_type, confidence, rationale) VALUES (?, ?, ?, ?, ?, ?)", (workspace_id, item_id, related_id, relation_type, float(payload.get("confidence", 1.0)), str(payload.get("rationale", ""))))
    return dict(rows("SELECT * FROM item_relations WHERE workspace_id = ? AND item_id = ? AND related_item_id = ? AND relation_type = ?", (workspace_id, item_id, related_id, relation_type))[0])


@app.get("/api/workspaces/{workspace_id}/items/{item_id}/relations")
def list_item_relations(workspace_id: int, item_id: int) -> list[dict]:
    if not rows("SELECT id FROM items WHERE id = ? AND workspace_id = ?", (item_id, workspace_id)):
        raise HTTPException(404, "Item not found")
    return [dict(row) for row in rows("SELECT * FROM item_relations WHERE workspace_id = ? AND (item_id = ? OR related_item_id = ?) ORDER BY created_at DESC", (workspace_id, item_id, item_id))]


@app.get("/api/workspaces/{workspace_id}/research/report")
def cited_research_report(workspace_id: int, q: str = Query(min_length=1, max_length=500), limit: int = Query(25, ge=1, le=100)) -> dict:
    packet = research_packet(workspace_id, q, limit)
    item_ids = [item["id"] for item in packet["observations"]]
    claims = verification_workspace(workspace_id)["claims"]
    return {
        "title": f"Synoptic research report: {q}",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "question": q,
        "observations": packet["observations"],
        "evidence": packet["evidence"],
        "claims": claims,
        "citations": [{"item_id": item_id, "citation": f"[{index}]", "url": next((item["url"] for item in packet["observations"] if item["id"] == item_id), None)} for index, item_id in enumerate(item_ids, start=1)],
        "policy": "This report is a deterministic evidence packet. It does not add unsupported conclusions.",
    }


@app.post("/api/workspaces/{workspace_id}/{workflow_type}", status_code=201)
def create_workflow_api(workspace_id: int, workflow_type: str, payload: WorkflowCreate) -> dict:
    if workflow_type not in WORKFLOW_TYPES: raise HTTPException(404, "Unknown workflow type")
    data = payload.model_dump(exclude_none=True)
    data.update(data.pop("config", {}))
    return _workflow_or_400(create_workflow, workspace_id, workflow_type, data)


@app.get("/api/workspaces/{workspace_id}/{workflow_type}")
def list_workflow_api(workspace_id: int, workflow_type: str) -> list[dict]:
    if workflow_type not in WORKFLOW_TYPES: raise HTTPException(404, "Unknown workflow type")
    return _workflow_or_400(list_workflows, workspace_id, workflow_type)


@app.get("/api/workspaces/{workspace_id}/{workflow_type}/{workflow_id}")
def get_workflow_api(workspace_id: int, workflow_type: str, workflow_id: int) -> dict:
    if workflow_type not in WORKFLOW_TYPES: raise HTTPException(404, "Unknown workflow type")
    result = _workflow_or_400(get_workflow, workflow_type, workflow_id)
    if result.get("workspace_id") != workspace_id: raise HTTPException(404, "Workflow not found")
    return result


@app.post("/api/workspaces/{workspace_id}/{workflow_type}/{workflow_id}/links", status_code=201)
def link_workflow_api(workspace_id: int, workflow_type: str, workflow_id: int, payload: WorkflowLinkCreate) -> dict:
    if workflow_type not in WORKFLOW_TYPES: raise HTTPException(404, "Unknown workflow type")
    return _workflow_or_400(link_workflow, workspace_id, workflow_type, workflow_id, payload.target_type, payload.target_id, payload.relation, payload.note)


@app.post("/api/workspaces/{workspace_id}/{workflow_type}/{workflow_id}/tasks", status_code=201)
def task_workflow_api(workspace_id: int, workflow_type: str, workflow_id: int, payload: WorkflowTaskCreate) -> dict:
    if workflow_type not in WORKFLOW_TYPES: raise HTTPException(404, "Unknown workflow type")
    return _workflow_or_400(add_task, workspace_id, workflow_type, workflow_id, payload.title, payload.description, payload.due_at)


@app.get("/api/geospatial/extract")
def geospatial_extract(text: str = Query(min_length=1, max_length=20_000), source: str = "text") -> list[dict]:
    return [location.to_dict() for location in extract_locations(text, source=source)]


@app.post("/api/geospatial/geocode")
def geospatial_geocode(payload: dict) -> list[dict]:
    try:
        return geocode(str(payload.get("query", "")), country_codes=payload.get("country_codes"), limit=int(payload.get("limit", 5)))
    except GeocodingError as exc:
        raise HTTPException(503, str(exc)) from exc


@app.post("/api/workspaces/{workspace_id}/geospatial/locations/{location_id}/resolve")
def resolve_workspace_location(workspace_id: int, location_id: int, payload: dict) -> dict:
    found = rows("SELECT * FROM locations WHERE id = ? AND workspace_id = ?", (location_id, workspace_id))
    if not found:
        raise HTTPException(404, "Location not found")
    candidate = payload.get("candidate") if isinstance(payload.get("candidate"), dict) else payload
    try:
        latitude, longitude = validate_coordinates(candidate.get("latitude"), candidate.get("longitude"))
    except (AttributeError, ValueError, TypeError) as exc:
        raise HTTPException(400, "candidate latitude and longitude are required and must be valid") from exc
    evidence_id = payload.get("evidence_id")
    verified = bool(payload.get("verified", False))
    if verified:
        if evidence_id is None or not rows("SELECT id FROM evidence_fragments WHERE id = ? AND workspace_id = ?", (evidence_id, workspace_id)):
            raise HTTPException(400, "verified resolution requires workspace evidence_id")
    provenance = candidate.get("provider", "user")
    execute(
        "UPDATE locations SET latitude = ?, longitude = ?, provenance = ?, confidence = ?, resolution_status = ?, verified = ? WHERE id = ? AND workspace_id = ?",
        (latitude, longitude, str(provenance), float(payload.get("confidence", candidate.get("importance") or 0.6)), "verified" if verified else "candidate", int(verified), location_id, workspace_id),
    )
    if evidence_id:
        execute("UPDATE item_locations SET evidence_id = ? WHERE location_id = ? AND item_id IN (SELECT id FROM items WHERE workspace_id = ?)", (evidence_id, location_id, workspace_id))
    return dict(rows("SELECT * FROM locations WHERE id = ?", (location_id,))[0])


@app.post("/api/geospatial/normalize")
def geospatial_normalize(payload: dict) -> dict:
    try:
        normalized = dict(payload)
        normalized.setdefault("source", "record")
        return normalize_location(normalized)
    except ValueError as exc: raise HTTPException(400, str(exc)) from exc


@app.get("/api/geospatial/distance")
def geospatial_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> dict:
    try: return {"kilometers": round(haversine_km((lat1, lon1), (lat2, lon2)), 3)}
    except ValueError as exc: raise HTTPException(400, str(exc)) from exc


@app.post("/api/workspaces/{workspace_id}/geospatial/locations", status_code=201)
def create_workspace_location(workspace_id: int, payload: dict) -> dict:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    try:
        normalized = normalize_location(payload)
    except ValueError as exc:
        raise HTTPException(400, str(exc)) from exc
    label = str(normalized.get("label") or normalized.get("name") or "Unnamed location").strip()
    location_id = execute(
        "INSERT OR IGNORE INTO locations(workspace_id, label, kind, country_code, region_code, latitude, longitude, provenance, confidence) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (workspace_id, label, normalized.get("kind", "mentioned"), normalized.get("country_code"), normalized.get("region_code"), normalized.get("latitude"), normalized.get("longitude"), normalized.get("source", "explicit"), float(normalized.get("confidence", 1.0))),
    )
    stored = rows("SELECT * FROM locations WHERE workspace_id = ? AND label = ? AND latitude IS ? AND longitude IS ? ORDER BY id DESC LIMIT 1", (workspace_id, label, normalized.get("latitude"), normalized.get("longitude")))
    return dict(stored[0]) if stored else {"id": location_id, "workspace_id": workspace_id, "label": label}


@app.post("/api/workspaces/{workspace_id}/geospatial/items/{item_id}/link", status_code=201)
def link_item_location(workspace_id: int, item_id: int, payload: dict) -> dict:
    location_id = int(payload.get("location_id", 0))
    if not rows("SELECT id FROM items WHERE id = ? AND workspace_id = ?", (item_id, workspace_id)):
        raise HTTPException(404, "Item not found")
    if not rows("SELECT id FROM locations WHERE id = ? AND workspace_id = ?", (location_id, workspace_id)):
        raise HTTPException(404, "Location not found")
    execute("INSERT OR IGNORE INTO item_locations(item_id, location_id, relation, evidence_id) VALUES (?, ?, ?, ?)", (item_id, location_id, payload.get("relation", "mentioned"), payload.get("evidence_id")))
    return dict(rows("SELECT * FROM item_locations WHERE item_id = ? AND location_id = ? AND relation = ?", (item_id, location_id, payload.get("relation", "mentioned")))[0])


@app.get("/api/workspaces/{workspace_id}/map/markers")
def map_markers(workspace_id: int) -> list[dict]:
    return [dict(row) for row in rows(
        """SELECT l.*, COUNT(DISTINCT il.item_id) AS item_count,
                  GROUP_CONCAT(DISTINCT ao.observation_type) AS observation_types
           FROM locations l LEFT JOIN item_locations il ON il.location_id = l.id
           LEFT JOIN area_observations ao ON ao.location_id = l.id
           WHERE l.workspace_id = ? AND l.latitude IS NOT NULL AND l.longitude IS NOT NULL
           GROUP BY l.id ORDER BY l.created_at DESC""", (workspace_id,)
    )]


@app.get("/api/workspaces/{workspace_id}/area-awareness")
def area_awareness(workspace_id: int, latitude: float, longitude: float, radius_km: float = Query(25, ge=0, le=500)) -> dict:
    markers = map_markers(workspace_id)
    nearby = []
    for marker in markers:
        distance = haversine_km((latitude, longitude), (marker["latitude"], marker["longitude"]))
        if distance <= radius_km:
            nearby.append({**marker, "distance_km": round(distance, 3)})
    return {"center": {"latitude": latitude, "longitude": longitude}, "radius_km": radius_km, "markers": sorted(nearby, key=lambda marker: marker["distance_km"])}


@app.post("/api/workspaces/{workspace_id}/route-awareness")
def route_awareness(workspace_id: int, payload: dict) -> dict:
    waypoints = payload.get("waypoints") or []
    if not isinstance(waypoints, list) or not waypoints:
        raise HTTPException(400, "waypoints must be a non-empty list of [latitude, longitude] pairs")
    radius_km = float(payload.get("radius_km", 25))
    if radius_km < 0 or radius_km > 500:
        raise HTTPException(400, "radius_km must be between 0 and 500")
    for point in waypoints:
        if not isinstance(point, (list, tuple)) or len(point) != 2:
            raise HTTPException(400, "each waypoint must be [latitude, longitude]")
    markers = map_markers(workspace_id)
    findings = []
    for marker in markers:
        distances = [haversine_km(point, (marker["latitude"], marker["longitude"])) for point in waypoints]
        if min(distances) <= radius_km:
            findings.append({**marker, "distance_km": round(min(distances), 3)})
    route_id = execute("INSERT INTO route_queries(workspace_id, waypoints, radius_km, result_count) VALUES (?, ?, ?, ?)", (workspace_id, json.dumps(waypoints), radius_km, len(findings)))
    return {"route_query_id": route_id, "waypoints": waypoints, "radius_km": radius_km, "findings": sorted(findings, key=lambda item: item["distance_km"]), "limitation": "This reports indexed source-backed observations near supplied waypoints; it does not calculate a navigable route or assert safety."}


@app.post("/api/workspaces/{workspace_id}/research/questions", status_code=201)
def create_question(workspace_id: int, payload: ResearchQuestionCreate) -> dict:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    question_id = execute(
        "INSERT INTO research_questions(workspace_id, question) VALUES (?, ?)",
        (workspace_id, payload.question.strip()),
    )
    return dict(rows("SELECT * FROM research_questions WHERE id = ?", (question_id,))[0])


@app.get("/api/workspaces/{workspace_id}/research/packet")
def research_packet(
    workspace_id: int,
    q: str = Query(min_length=1, max_length=500),
    limit: int = Query(10, ge=1, le=25),
) -> dict:
    # This route is also called by the command/test layer as a normal Python
    # function.  FastAPI's Query sentinel is only resolved during HTTP
    # dispatch, so normalize the default before passing it to search_items.
    limit_value = limit if isinstance(limit, int) else 10
    results = search_items(workspace_id, q=q, limit=limit_value)
    item_ids = [item.id for item in results]
    evidence: list[dict] = []
    if item_ids:
        placeholders = ", ".join("?" for _ in item_ids)
        evidence = [dict(row) for row in rows(
            f"SELECT * FROM evidence_fragments WHERE workspace_id = ? AND item_id IN ({placeholders}) ORDER BY id DESC",
            tuple([workspace_id, *item_ids]),
        )]
    return {
        "workspace_id": workspace_id,
        "question": q,
        "observations": [item.model_dump() for item in results],
        "evidence": evidence,
        "model_input_policy": "Only the returned observations and evidence may be passed to an optional model.",
    }


@app.post("/api/workspaces/{workspace_id}/commands")
def execute_command(workspace_id: int, payload: CommandRequest) -> dict:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    command = interpret(payload.text)
    if payload.action == "preview":
        return _create_command_preview(workspace_id, payload.text, command)
    if payload.action in {"confirm", "cancel"}:
        return _complete_command_session(workspace_id, payload, command)
    if command.requires_confirmation and not payload.confirm:
        preview = _create_command_preview(workspace_id, payload.text, command)
        preview["status"] = "confirmation_required"
        return preview
    return _execute_canonical_command(workspace_id, command, payload.text)


COMMAND_SESSION_TTL_SECONDS = 300


def _command_fingerprint(text: str, command) -> str:
    canonical = json.dumps(
        {"text": " ".join(text.strip().lower().split()), "intent": command.intent, "slots": command.slots},
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _audit_command(workspace_id: int, event_type: str, command_text: str, command, outcome: str, session_id: str | None = None, details: dict | None = None) -> None:
    execute(
        """INSERT INTO command_audit_events
           (workspace_id, session_id, event_type, intent, command_text, outcome, details_json)
           VALUES (?, ?, ?, ?, ?, ?, ?)""",
        (workspace_id, session_id, event_type, command.intent, command_text, outcome, json.dumps(details or {}, sort_keys=True)),
    )


def _create_command_preview(workspace_id: int, text: str, command) -> dict:
    session_id = uuid.uuid4().hex
    token = secrets.token_urlsafe(32)
    expires_at = datetime.now(timezone.utc) + timedelta(seconds=COMMAND_SESSION_TTL_SECONDS)
    execute(
        """INSERT INTO command_sessions
           (id, workspace_id, command_text, command_fingerprint, intent, slots_json, explanation, token_hash, expires_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (session_id, workspace_id, text.strip(), _command_fingerprint(text, command), command.intent,
         json.dumps(command.slots, sort_keys=True), command.explanation,
         hashlib.sha256(token.encode("utf-8")).hexdigest(), expires_at.isoformat()),
    )
    _audit_command(workspace_id, "previewed", text, command, "pending_confirmation", session_id, {"expires_at": expires_at.isoformat()})
    return {"status": "preview_ready", "command": command.intent, "text": text.strip(), "explanation": command.explanation,
            "slots": command.slots, "session_id": session_id, "confirmation_token": token,
            "expires_at": expires_at.isoformat()}


def _parse_expiry(value: str) -> datetime:
    parsed = datetime.fromisoformat(value)
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def _complete_command_session(workspace_id: int, payload: CommandRequest, command) -> dict:
    if not payload.session_id or not payload.confirmation_token:
        raise HTTPException(400, "A command session and confirmation token are required")
    session_rows = rows("SELECT * FROM command_sessions WHERE id = ? AND workspace_id = ?", (payload.session_id, workspace_id))
    if not session_rows:
        raise HTTPException(409, "Command preview is stale or no longer exists")
    session = session_rows[0]
    supplied_hash = hashlib.sha256(payload.confirmation_token.encode("utf-8")).hexdigest()
    if not secrets.compare_digest(session["token_hash"], supplied_hash):
        raise HTTPException(409, "Command preview token is invalid or stale")
    if session["status"] != "pending":
        raise HTTPException(409, f"Command preview is already {session['status']}")
    if _parse_expiry(session["expires_at"]) <= datetime.now(timezone.utc):
        execute("UPDATE command_sessions SET status = 'expired', completed_at = CURRENT_TIMESTAMP WHERE id = ?", (payload.session_id,))
        _audit_command(workspace_id, "expired", session["command_text"], command, "expired", payload.session_id)
        raise HTTPException(409, "Command preview has expired")
    if _command_fingerprint(payload.text, command) != session["command_fingerprint"]:
        _audit_command(workspace_id, "rejected", payload.text, command, "stale_text", payload.session_id)
        raise HTTPException(409, "Command text no longer matches the preview")
    if payload.action == "cancel":
        with connect() as db:
            claimed = db.execute(
                "UPDATE command_sessions SET status = 'cancelled', completed_at = CURRENT_TIMESTAMP "
                "WHERE id = ? AND workspace_id = ? AND status = 'pending'",
                (payload.session_id, workspace_id),
            )
        if claimed.rowcount != 1:
            raise HTTPException(409, "Command preview is no longer pending")
        _audit_command(workspace_id, "cancelled", session["command_text"], command, "cancelled", payload.session_id)
        return {"status": "cancelled", "command": session["intent"], "session_id": payload.session_id}
    with connect() as db:
        claimed = db.execute(
            "UPDATE command_sessions SET status = 'confirmed', completed_at = CURRENT_TIMESTAMP "
            "WHERE id = ? AND workspace_id = ? AND status = 'pending'",
            (payload.session_id, workspace_id),
        )
    if claimed.rowcount != 1:
        raise HTTPException(409, "Command preview is no longer pending")
    try:
        result = _execute_canonical_command(workspace_id, command, payload.text, audit=False)
    except Exception as exc:
        _audit_command(workspace_id, "confirmed", payload.text, command, "failed", payload.session_id, {"error": str(exc)})
        raise
    _audit_command(workspace_id, "confirmed", payload.text, command, "executed", payload.session_id)
    result.update({"status": "executed", "session_id": payload.session_id})
    return result


def _execute_canonical_command(workspace_id: int, command, command_text: str, audit: bool = True) -> dict:
    if command.intent == "help":
        result = {"status": "ok", "command": command.intent, "result": help_text()}
    elif command.intent == "list_sources":
        result = {"status": "ok", "command": command.intent, "result": [dict(row) for row in rows("SELECT id, name, url, kind FROM sources WHERE workspace_id = ? ORDER BY name", (workspace_id,))]}
    elif command.intent == "add_source":
        source_url = command.slots["url"]
        hostname = urlparse(source_url).netloc or source_url
        source = add_source(workspace_id, SourceCreate(name=hostname, url=source_url))
        result = {"status": "ok", "command": command.intent, "result": source.model_dump()}
    elif command.intent == "recent":
        result = {"status": "ok", "command": command.intent, "result": [item.model_dump() for item in list_items(workspace_id, limit=20)]}
    elif command.intent == "search":
        found = search_items(workspace_id, q=command.slots["query"], limit=20)
        result = {"status": "ok", "command": command.intent, "result": [item.model_dump() for item in found]}
    elif command.intent == "question":
        result = {"status": "ok", "command": command.intent, "result": create_question(workspace_id, ResearchQuestionCreate(question=command.slots["question"]))}
    elif command.intent == "ingest":
        result = {"status": "ok", "command": command.intent, "result": ingest_workspace(workspace_id).model_dump()}
    else:
        result = {"status": "unmatched", "command": command.intent, "explanation": command.explanation, "available": help_text()}
    if audit:
        _audit_command(workspace_id, "executed", command_text, command, result["status"], details={"surface": "canonical_command_api"})
    return result


@app.get("/api/workspaces/{workspace_id}/export")
def export_workspace(workspace_id: int) -> JSONResponse:
    workspace_rows = rows("SELECT * FROM workspaces WHERE id = ?", (workspace_id,))
    if not workspace_rows:
        raise HTTPException(404, "Workspace not found")
    return JSONResponse({
        "workspace": _workspace(workspace_rows[0]).model_dump(),
        "sources": [dict(row) for row in rows(
            "SELECT * FROM sources WHERE workspace_id = ? ORDER BY id", (workspace_id,)
        )],
        "items": [_item(row).model_dump() for row in rows(
            "SELECT * FROM items WHERE workspace_id = ? ORDER BY collected_at DESC",
            (workspace_id,),
        )],
    })


@app.get("/api/workspaces/{workspace_id}/sources.opml")
def export_opml(workspace_id: int) -> Response:
    workspace_rows = rows("SELECT * FROM workspaces WHERE id = ?", (workspace_id,))
    if not workspace_rows:
        raise HTTPException(404, "Workspace not found")
    sources = rows("SELECT * FROM sources WHERE workspace_id = ? ORDER BY name", (workspace_id,))
    outlines = "\n".join(
        f'    <outline text="{_xml_escape(source["name"])}" title="{_xml_escape(source["name"])}" type="rss" xmlUrl="{_xml_escape(source["url"])}" />'
        for source in sources
    )
    body = f'''<?xml version="1.0" encoding="UTF-8"?>
<opml version="2.0"><head><title>{_xml_escape(workspace_rows[0]["name"])}</title></head><body>
{outlines}
</body></opml>'''
    return Response(content=body, media_type="text/xml", headers={"Content-Disposition": "attachment; filename=synoptic-sources.opml"})


@app.post("/api/workspaces/{workspace_id}/sources/import-opml")
async def import_opml(workspace_id: int, file: UploadFile = File(...)) -> dict:
    import xml.etree.ElementTree as ET
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    try:
        root = ET.fromstring(await file.read())
    except ET.ParseError as exc:
        raise HTTPException(400, "Invalid OPML document") from exc
    imported = 0
    skipped = 0
    for outline in root.findall(".//outline"):
        url = outline.attrib.get("xmlUrl") or outline.attrib.get("url")
        if not url or not url.startswith(("http://", "https://")):
            continue
        name = outline.attrib.get("text") or outline.attrib.get("title") or url
        try:
            execute("INSERT INTO sources(workspace_id, name, url, kind) VALUES (?, ?, ?, 'rss')", (workspace_id, name[:160], url))
            imported += 1
        except Exception as exc:
            if "UNIQUE constraint" in str(exc):
                skipped += 1
            else:
                raise
    return {"imported": imported, "skipped": skipped}


@app.post("/api/workspaces/{workspace_id}/imports/file")
async def import_file(workspace_id: int, file: UploadFile = File(...)) -> dict:
    """Import one document or media file into the workspace and index it immediately."""
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    filename = Path(file.filename or "imported-file").name
    if not filename or filename in {".", ".."}:
        raise HTTPException(400, "A filename is required")
    payload = await file.read(MAX_FILE_BYTES + 1)
    if len(payload) > MAX_FILE_BYTES:
        raise HTTPException(413, f"File exceeds the {MAX_FILE_BYTES} byte import limit")
    import_dir = Path(os.getenv("SYNOPTIC_IMPORT_DIR", "synoptic-imports"))
    import_dir.mkdir(parents=True, exist_ok=True)
    stored = import_dir / f"{uuid.uuid4().hex[:12]}-{filename}"
    stored.write_bytes(payload)
    try:
        source_items, metadata = ingest_local_file(stored)
    except Exception as exc:
        stored.unlink(missing_ok=True)
        raise HTTPException(400, f"Could not ingest {filename}: {exc}") from exc

    source_url = f"file://{stored.resolve()}"
    suffix = stored.suffix.lower().lstrip(".") or "file"
    source_id = execute(
        """INSERT OR IGNORE INTO sources
           (workspace_id, name, url, kind, source_category, source_family, data_role,
            modality, access_mode, public_access, requires_api_key, license_notes)
           VALUES (?, ?, ?, 'file', 'user_provided', 'other', 'evidence', ?, 'local', 0, 0, ?)""",
        (workspace_id, filename, source_url,
         "media" if suffix in {"mp4", "m4v", "webm", "mov", "mkv", "avi", "mp3", "m4a", "aac", "wav", "flac", "ogg", "oga", "opus"} else "document",
         "Imported locally; license and provenance remain the user's responsibility."),
    )
    if not source_id:
        source_id = rows("SELECT id FROM sources WHERE workspace_id = ? AND url = ?", (workspace_id, source_url))[0]["id"]
    raw_hash = __import__("hashlib").sha256(payload).hexdigest()
    raw_id = execute(
        """INSERT OR IGNORE INTO raw_observations
           (workspace_id, source_id, payload, content_hash) VALUES (?, ?, ?, ?)""",
        (workspace_id, source_id, payload.decode("utf-8", errors="replace"), raw_hash),
    )
    if not raw_id:
        raw_id = rows("SELECT id FROM raw_observations WHERE source_id = ? AND content_hash = ?", (source_id, raw_hash))[0]["id"]
    inserted = 0
    workspace = rows("SELECT * FROM workspaces WHERE id = ?", (workspace_id,))[0]
    with connect() as db:
        for item in source_items:
            matched = match_topics(item.title, item.summary, workspace["topics"].split("\n"))
            cursor = db.execute(
                """INSERT OR IGNORE INTO items
                   (workspace_id, source_id, title, url, summary, published_at, content_hash, matched_topics, observation_type)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (workspace_id, source_id, item.title, item.url, item.summary, item.published_at,
                 item.content_hash, "\n".join(matched), "media" if suffix in {"mp4", "m4v", "webm", "mov", "mkv", "avi", "mp3", "m4a", "aac", "wav", "flac", "ogg", "oga", "opus"} else "document"),
            )
            if cursor.rowcount > 0:
                inserted += 1
                item_id = db.execute("SELECT id FROM items WHERE workspace_id = ? AND content_hash = ?", (workspace_id, item.content_hash)).fetchone()[0]
                db.execute("INSERT OR REPLACE INTO item_search(rowid, title, summary, matched_topics, language, country, region) VALUES (?, ?, ?, ?, ?, ?, ?)", (item_id, item.title, item.summary, "\n".join(matched), None, None, None))
                db.execute("INSERT INTO provenance_records(workspace_id, item_id, raw_observation_id, transformation) VALUES (?, ?, ?, ?)", (workspace_id, item_id, raw_id, "local_file_normalisation"))
                _persist_parser_location(db, workspace_id, item_id, item)
                _persist_extracted_locations(db, workspace_id, item_id, item.title, item.summary, item.url)
    return {"filename": filename, "source_id": source_id, "items": len(source_items), "inserted": inserted, "metadata": metadata}


def _xml_escape(value: str) -> str:
    from xml.sax.saxutils import escape
    return escape(str(value), {"'": "&apos;", '"': "&quot;"})


# The production image includes the lightweight frontend. Keeping this optional
# lets the API remain usable during backend-only development and testing.
FRONTEND_DIST = Path(os.getenv("SYNOPTIC_FRONTEND_DIST", Path(__file__).resolve().parent.parent / "frontend" / "dist"))
if FRONTEND_DIST.exists():
    app.mount("/", StaticFiles(directory=FRONTEND_DIST, html=True), name="frontend")
