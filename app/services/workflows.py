"""Shared persistence helpers for user-defined Follow, Research, Incident, Field, and Idea workflows."""

from __future__ import annotations

import json
import sqlite3
from typing import Any

WORKFLOW_TABLES = {
    "follow": "follows", "research": "research_projects", "incident": "incidents",
    "field": "field_tracks", "idea": "idea_tracks",
}
WORKFLOW_STATUSES = {
    "follow": {"active", "paused", "archived"}, "research": {"active", "paused", "archived"},
    "incident": {"open", "monitoring", "resolved", "archived"},
    "field": {"active", "paused", "archived"}, "idea": {"active", "paused", "archived"},
}


def _check(db: sqlite3.Connection, workspace_id: int) -> None:
    if db.execute("SELECT 1 FROM workspaces WHERE id = ?", (workspace_id,)).fetchone() is None:
        raise ValueError("workspace not found")


def create_workflow(db: sqlite3.Connection, workspace_id: int, workflow_type: str, data: dict[str, Any]) -> dict[str, Any]:
    _check(db, workspace_id)
    table = WORKFLOW_TABLES.get(workflow_type)
    if not table:
        raise ValueError("unknown workflow type")
    status = str(data.get("status") or ("open" if workflow_type == "incident" else "active"))
    if status not in WORKFLOW_STATUSES[workflow_type]:
        raise ValueError("invalid workflow status")
    common = (workspace_id, str(data.get("name") or data.get("title") or "").strip(), str(data.get("description") or "").strip())
    if not common[1]:
        raise ValueError("workflow name/title is required")
    if workflow_type == "incident":
        cursor = db.execute("INSERT INTO incidents(workspace_id,title,description,status,started_at,ended_at,current_assessment) VALUES (?,?,?,?,?,?,?)", (workspace_id, common[1], common[2], status, data.get("started_at"), data.get("ended_at"), data.get("current_assessment") or ""))
    else:
        scope = str(data.get("scope") or "") if workflow_type == "follow" else ""
        config = {key: value for key, value in data.items() if key not in {"name", "title", "description", "status", "scope"}}
        cursor = db.execute(f"INSERT INTO {table}(workspace_id,name,description,status,config_json{',scope' if workflow_type == 'follow' else ''}) VALUES (?,?,?,?,?{',?' if workflow_type == 'follow' else ''})", (workspace_id, common[1], common[2], status, json.dumps(config, ensure_ascii=False), scope) if workflow_type == "follow" else (workspace_id, common[1], common[2], status, json.dumps(config, ensure_ascii=False)))
    return get_workflow(db, workflow_type, cursor.lastrowid)


def get_workflow(db: sqlite3.Connection, workflow_type: str, workflow_id: int) -> dict[str, Any]:
    table = WORKFLOW_TABLES.get(workflow_type)
    if not table:
        raise ValueError("unknown workflow type")
    row = db.execute(f"SELECT * FROM {table} WHERE id = ?", (workflow_id,)).fetchone()
    if row is None:
        raise ValueError("workflow not found")
    result = dict(row)
    if "config_json" in result:
        try: result["config"] = json.loads(result.pop("config_json"))
        except json.JSONDecodeError: result["config"] = {}
    result["workflow_type"] = workflow_type
    result["links"] = [dict(link) for link in db.execute("SELECT * FROM workflow_links WHERE workflow_type = ? AND workflow_id = ? ORDER BY id", (workflow_type, workflow_id))]
    result["tasks"] = [dict(task) for task in db.execute("SELECT * FROM workflow_tasks WHERE workflow_type = ? AND workflow_id = ? ORDER BY id", (workflow_type, workflow_id))]
    return result


def list_workflows(db: sqlite3.Connection, workspace_id: int, workflow_type: str) -> list[dict[str, Any]]:
    _check(db, workspace_id)
    table = WORKFLOW_TABLES.get(workflow_type)
    if not table: raise ValueError("unknown workflow type")
    return [get_workflow(db, workflow_type, row["id"]) for row in db.execute(f"SELECT id FROM {table} WHERE workspace_id = ? ORDER BY updated_at DESC, id DESC", (workspace_id,))]


def link_workflow(db: sqlite3.Connection, workspace_id: int, workflow_type: str, workflow_id: int, target_type: str, target_id: int, relation: str = "related", note: str = "") -> dict[str, Any]:
    get_workflow(db, workflow_type, workflow_id)
    allowed = {"item": "items", "evidence": "evidence_fragments", "claim": "claims", "entity": "entities", "source": "sources"}
    table = allowed.get(target_type)
    if not table or db.execute(f"SELECT 1 FROM {table} WHERE id = ? AND workspace_id = ?", (target_id, workspace_id)).fetchone() is None:
        raise ValueError("target not found in workspace")
    db.execute("INSERT OR IGNORE INTO workflow_links(workspace_id,workflow_type,workflow_id,target_type,target_id,relation,note) VALUES (?,?,?,?,?,?,?)", (workspace_id, workflow_type, workflow_id, target_type, target_id, relation, note))
    return dict(db.execute("SELECT * FROM workflow_links WHERE workflow_type=? AND workflow_id=? AND target_type=? AND target_id=? AND relation=?", (workflow_type, workflow_id, target_type, target_id, relation)).fetchone())


def add_task(db: sqlite3.Connection, workspace_id: int, workflow_type: str, workflow_id: int, title: str, description: str = "", due_at: str | None = None) -> dict[str, Any]:
    get_workflow(db, workflow_type, workflow_id)
    if not title.strip(): raise ValueError("task title is required")
    cursor = db.execute("INSERT INTO workflow_tasks(workspace_id,workflow_type,workflow_id,title,description,due_at) VALUES (?,?,?,?,?,?)", (workspace_id, workflow_type, workflow_id, title.strip(), description.strip(), due_at))
    return dict(db.execute("SELECT * FROM workflow_tasks WHERE id = ?", (cursor.lastrowid,)).fetchone())


def set_workflow_status(db: sqlite3.Connection, workspace_id: int, workflow_type: str, workflow_id: int, status: str) -> dict[str, Any]:
    if status not in WORKFLOW_STATUSES.get(workflow_type, set()):
        raise ValueError("invalid workflow status")
    table = WORKFLOW_TABLES.get(workflow_type)
    if not table:
        raise ValueError("unknown workflow type")
    if db.execute(f"SELECT 1 FROM {table} WHERE id = ? AND workspace_id = ?", (workflow_id, workspace_id)).fetchone() is None:
        raise ValueError("workflow not found")
    db.execute(f"UPDATE {table} SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ? AND workspace_id = ?", (status, workflow_id, workspace_id))
    return get_workflow(db, workflow_type, workflow_id)


def evaluate_follow(db: sqlite3.Connection, workspace_id: int, follow_id: int) -> list[dict[str, Any]]:
    follow = db.execute("SELECT * FROM follows WHERE id = ? AND workspace_id = ?", (follow_id, workspace_id)).fetchone()
    if follow is None:
        raise ValueError("follow not found")
    rule = db.execute("SELECT * FROM follow_rules WHERE follow_id = ? AND enabled = 1", (follow_id,)).fetchone()
    if rule is None:
        return []
    includes = [str(x).casefold() for x in json.loads(rule["include_terms"] or "[]")]
    excludes = [str(x).casefold() for x in json.loads(rule["exclude_terms"] or "[]")]
    items = db.execute("SELECT * FROM items WHERE workspace_id = ? ORDER BY id DESC LIMIT 500", (workspace_id,)).fetchall()
    alerts = []
    for item in items:
        haystack = f"{item['title']} {item['summary']}".casefold()
        if includes and not any(term in haystack for term in includes):
            continue
        if any(term in haystack for term in excludes):
            continue
        reason = "matched follow terms" if includes else "matched active follow"
        db.execute("INSERT OR IGNORE INTO workflow_alerts(workspace_id, workflow_type, workflow_id, item_id, reason) VALUES (?, 'follow', ?, ?, ?)", (workspace_id, follow_id, item["id"], reason))
    alerts = [dict(row) for row in db.execute("SELECT * FROM workflow_alerts WHERE workspace_id = ? AND workflow_type = 'follow' AND workflow_id = ? AND status = 'new' ORDER BY id DESC", (workspace_id, follow_id))]
    return alerts
