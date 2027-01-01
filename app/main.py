from datetime import datetime, timezone
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query, UploadFile, File
from fastapi.responses import JSONResponse, Response
from fastapi.staticfiles import StaticFiles

from app.db import connect, execute, init_db, rows
from app.schemas import (
    IngestionResult,
    Item,
    Source,
    SourceCreate,
    SourceUpdate,
    Workspace,
    WorkspaceCreate,
)
from app.services.matching import match_topics, normalise_topics
from app.services.rss import fetch_feed
from app.services.web import discover_feeds, fetch_webpage

@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    yield


app = FastAPI(title="Synoptic", version="0.2.0", lifespan=lifespan)


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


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
        matched_topics=[topic for topic in row["matched_topics"].split("\\n") if topic],
        collected_at=row["collected_at"],
    )


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "synoptic", "version": "0.2.0"}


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


@app.post("/api/workspaces/{workspace_id}/sources", response_model=Source, status_code=201)
def add_source(workspace_id: int, payload: SourceCreate) -> Source:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    try:
        source_id = execute(
            "INSERT INTO sources(workspace_id, name, url, kind) VALUES (?, ?, ?, ?)",
            (workspace_id, payload.name.strip(), str(payload.url), payload.kind),
        )
    except Exception as exc:
        if "UNIQUE constraint" in str(exc):
            raise HTTPException(409, "This source is already in the workspace") from exc
        raise
    return _source(rows("SELECT * FROM sources WHERE id = ?", (source_id,))[0])


@app.patch("/api/workspaces/{workspace_id}/sources/{source_id}", response_model=Source)
def update_source(workspace_id: int, source_id: int, payload: SourceUpdate) -> Source:
    source_rows = rows(
        "SELECT * FROM sources WHERE id = ? AND workspace_id = ?", (source_id, workspace_id)
    )
    if not source_rows:
        raise HTTPException(404, "Source not found")
    changes = payload.model_dump(exclude_none=True)
    if not changes:
        return _source(source_rows[0])
    values = []
    assignments = []
    for key, value in changes.items():
        assignments.append(f"{key} = ?")
        values.append(str(value) if key == "url" else value)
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
    return _source(rows("SELECT * FROM sources WHERE id = ?", (source_id,))[0])


@app.delete("/api/workspaces/{workspace_id}/sources/{source_id}", status_code=204)
def delete_source(workspace_id: int, source_id: int) -> None:
    if not rows("SELECT id FROM sources WHERE id = ? AND workspace_id = ?", (source_id, workspace_id)):
        raise HTTPException(404, "Source not found")
    execute("DELETE FROM sources WHERE id = ? AND workspace_id = ?", (source_id, workspace_id))


@app.get("/api/workspaces/{workspace_id}/sources", response_model=list[Source])
def list_sources(workspace_id: int) -> list[Source]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    return [
        _source(row)
        for row in rows(
            "SELECT * FROM sources WHERE workspace_id = ? ORDER BY id DESC", (workspace_id,)
        )
    ]


@app.get("/api/discover")
def discover_sources(url: str = Query(min_length=8, max_length=2048)) -> dict:
    if not url.startswith(("http://", "https://")):
        raise HTTPException(400, "Only HTTP and HTTPS URLs can be discovered")
    try:
        feeds = discover_feeds(url)
    except Exception as exc:
        raise HTTPException(502, f"Could not inspect source: {type(exc).__name__}") from exc
    return {"url": url, "feeds": feeds}


@app.get("/api/workspaces/{workspace_id}/sources/health")
def source_health(workspace_id: int) -> list[dict]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    return [dict(row) for row in rows(
        """
        SELECT id, name, url, kind, last_checked_at, last_success_at,
               last_error, consecutive_failures
        FROM sources WHERE workspace_id = ? ORDER BY name
        """,
        (workspace_id,),
    )]


@app.post("/api/workspaces/{workspace_id}/ingest", response_model=IngestionResult)
def ingest_workspace(workspace_id: int) -> IngestionResult:
    workspace_rows = rows("SELECT * FROM workspaces WHERE id = ?", (workspace_id,))
    if not workspace_rows:
        raise HTTPException(404, "Workspace not found")

    workspace = workspace_rows[0]
    source_rows = rows("SELECT * FROM sources WHERE workspace_id = ?", (workspace_id,))
    run_id = execute("INSERT INTO ingestion_runs(workspace_id) VALUES (?)", (workspace_id,))
    inserted = 0
    fetched = 0
    errors: list[str] = []

    for source in source_rows:
        checked_at = _now()
        execute("UPDATE sources SET last_checked_at = ? WHERE id = ?", (checked_at, source["id"]))
        try:
            if source["kind"] == "webpage":
                source_items = [fetch_webpage(source["url"])]
            else:
                feed_response = fetch_feed(
                    source["url"],
                    etag=source["etag"],
                    last_modified=source["last_modified"],
                )
                source_items = feed_response.items
                execute(
                    "UPDATE sources SET etag = ?, last_modified = ? WHERE id = ?",
                    (feed_response.etag, feed_response.last_modified, source["id"]),
                )
            fetched += len(source_items)

            with connect() as db:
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
                         content_hash, matched_topics)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                        """,
                        (
                            workspace_id, source["id"], item.title, item.url, item.summary,
                            item.published_at, item.content_hash, "\n".join(matched),
                        ),
                    )
                    inserted += int(cursor.rowcount > 0)

            execute(
                """
                UPDATE sources
                SET last_success_at = ?, last_error = NULL, consecutive_failures = 0
                WHERE id = ?
                """,
                (checked_at, source["id"]),
            )
        except Exception as exc:
            message = f"{source['name']}: {type(exc).__name__}: {exc}"
            errors.append(message[:500])
            execute(
                """
                UPDATE sources
                SET last_error = ?, consecutive_failures = consecutive_failures + 1
                WHERE id = ?
                """,
                (message[:500], source["id"]),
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


@app.get("/api/workspaces/{workspace_id}/items", response_model=list[Item])
def list_items(
    workspace_id: int,
    limit: int = Query(100, ge=1, le=500),
    q: str | None = None,
    source_id: int | None = None,
    topic: str | None = None,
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

    query = (
        "SELECT * FROM items WHERE " + " AND ".join(conditions)
        + " ORDER BY collected_at DESC LIMIT ?"
    )
    params.append(limit)
    return [_item(row) for row in rows(query, tuple(params))]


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


def _xml_escape(value: str) -> str:
    from xml.sax.saxutils import escape
    return escape(str(value), {"'": "&apos;", '"': "&quot;"})


# The production image includes the lightweight frontend. Keeping this optional
# lets the API remain usable during backend-only development and testing.
FRONTEND_DIST = Path(__file__).resolve().parent.parent / "frontend" / "dist"
if FRONTEND_DIST.exists():
    app.mount("/", StaticFiles(directory=FRONTEND_DIST, html=True), name="frontend")
