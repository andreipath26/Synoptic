from fastapi import FastAPI, HTTPException

from app.db import execute, init_db, rows
from app.schemas import Item, Source, SourceCreate, Workspace, WorkspaceCreate
from app.services.matching import match_topics, normalise_topics
from app.services.rss import fetch_feed

app = FastAPI(title="Synoptic", version="0.1.0")


@app.on_event("startup")
def startup() -> None:
    init_db()


def _workspace(row) -> Workspace:
    return Workspace(
        id=row["id"],
        name=row["name"],
        description=row["description"],
        topics=[topic for topic in row["topics"].split("\\n") if topic],
        created_at=row["created_at"],
    )


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "synoptic"}


@app.post("/api/workspaces", response_model=Workspace, status_code=201)
def create_workspace(payload: WorkspaceCreate) -> Workspace:
    topics = normalise_topics(payload.topics)
    workspace_id = execute(
        "INSERT INTO workspaces(name, description, topics) VALUES (?, ?, ?)",
        (payload.name.strip(), payload.description.strip(), "\\n".join(topics)),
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
            "INSERT INTO sources(workspace_id, name, url) VALUES (?, ?, ?)",
            (workspace_id, payload.name.strip(), str(payload.url)),
        )
    except Exception as exc:
        if "UNIQUE constraint" in str(exc):
            raise HTTPException(409, "This source is already in the workspace") from exc
        raise
    return Source(**dict(rows("SELECT * FROM sources WHERE id = ?", (source_id,))[0]))


@app.get("/api/workspaces/{workspace_id}/sources", response_model=list[Source])
def list_sources(workspace_id: int) -> list[Source]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    return [Source(**dict(row)) for row in rows(
        "SELECT * FROM sources WHERE workspace_id = ? ORDER BY id DESC", (workspace_id,)
    )]


@app.post("/api/workspaces/{workspace_id}/ingest")
def ingest_workspace(workspace_id: int) -> dict[str, int]:
    workspace_rows = rows("SELECT * FROM workspaces WHERE id = ?", (workspace_id,))
    if not workspace_rows:
        raise HTTPException(404, "Workspace not found")
    workspace = workspace_rows[0]
    source_rows = rows("SELECT * FROM sources WHERE workspace_id = ?", (workspace_id,))
    inserted = 0
    fetched = 0
    for source in source_rows:
        feed_items = fetch_feed(source["url"])
        fetched += len(feed_items)
        for item in feed_items:
            matched = match_topics(item.title, item.summary, workspace["topics"].split("\\n"))
            if not matched and workspace["topics"].strip():
                continue
            with __import__("app.db", fromlist=["connect"]).connect() as db:
                cursor = db.execute(
                    """
                    INSERT OR IGNORE INTO items
                    (workspace_id, source_id, title, url, summary, published_at, content_hash, matched_topics)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        workspace_id, source["id"], item.title, item.url, item.summary,
                        item.published_at, item.content_hash, "\\n".join(matched),
                    ),
                )
                inserted += int(cursor.rowcount > 0)
    return {"sources": len(source_rows), "fetched": fetched, "inserted": inserted}


@app.get("/api/workspaces/{workspace_id}/items", response_model=list[Item])
def list_items(workspace_id: int, limit: int = 100) -> list[Item]:
    if not rows("SELECT id FROM workspaces WHERE id = ?", (workspace_id,)):
        raise HTTPException(404, "Workspace not found")
    limit = max(1, min(limit, 500))
    result = []
    for row in rows(
        "SELECT * FROM items WHERE workspace_id = ? ORDER BY collected_at DESC LIMIT ?",
        (workspace_id, limit),
    ):
        result.append(Item(
            id=row["id"], workspace_id=row["workspace_id"], source_id=row["source_id"],
            title=row["title"], url=row["url"], summary=row["summary"],
            published_at=row["published_at"],
            matched_topics=[topic for topic in row["matched_topics"].split("\\n") if topic],
            collected_at=row["collected_at"],
        ))
    return result
