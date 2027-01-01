import sqlite3

from app.db import init_db
from app.services.workflows import add_task, create_workflow, link_workflow, list_workflows


def test_workflow_objects_share_workspace_links_and_tasks(tmp_path, monkeypatch):
    database = tmp_path / "workflows.sqlite3"
    monkeypatch.setattr("app.db.DATABASE_PATH", database)
    init_db()
    db = sqlite3.connect(database); db.row_factory = sqlite3.Row
    workspace = db.execute("INSERT INTO workspaces(name) VALUES ('Research')").lastrowid
    source = db.execute("INSERT INTO sources(workspace_id,name,url) VALUES (?, 'Source', 'https://example.test')", (workspace,)).lastrowid
    item = db.execute("INSERT INTO items(workspace_id,source_id,title,url,summary,content_hash) VALUES (?,?,'Item','https://example.test/item','Text','workflow-hash')", (workspace, source)).lastrowid
    db.commit()
    follow = create_workflow(db, workspace, "follow", {"name": "Track floods", "scope": "public warnings", "topics": ["flood"]})
    project = create_workflow(db, workspace, "research", {"name": "Flood research", "questions": ["What changed?"]})
    incident = create_workflow(db, workspace, "incident", {"title": "River incident", "started_at": "2027-01-01"})
    assert follow["scope"] == "public warnings"
    assert project["config"]["questions"] == ["What changed?"]
    assert incident["status"] == "open"
    link_workflow(db, workspace, "follow", follow["id"], "item", item, "matched")
    add_task(db, workspace, "research", project["id"], "Verify first report")
    db.commit()
    stored = list_workflows(db, workspace, "follow")[0]
    assert stored["links"][0]["target_id"] == item
    assert list_workflows(db, workspace, "research")[0]["tasks"][0]["title"] == "Verify first report"
