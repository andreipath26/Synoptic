import sqlite3

import pytest

from app.db import init_db
from app.services.claims import (
    add_annotation,
    claim_evidence,
    create_claim,
    create_evidence_location,
    get_evidence_location,
    list_evidence_locations,
    link_claim_evidence,
    list_annotations,
    refresh_verification_status,
)


def prepared_db(tmp_path, monkeypatch):
    database = tmp_path / "claims.sqlite3"
    monkeypatch.setattr("app.db.DATABASE_PATH", database)
    init_db()
    db = sqlite3.connect(database)
    db.row_factory = sqlite3.Row
    workspace = db.execute("INSERT INTO workspaces(name) VALUES ('Research')").lastrowid
    source = db.execute("INSERT INTO sources(workspace_id, name, url) VALUES (?, 'Source', 'https://example.test')", (workspace,)).lastrowid
    item = db.execute(
        "INSERT INTO items(workspace_id, source_id, title, url, summary, content_hash) VALUES (?, ?, 'Item', 'https://example.test/item', 'Observed text', 'hash')",
        (workspace, source),
    ).lastrowid
    evidence = db.execute(
        "INSERT INTO evidence_fragments(workspace_id, item_id, quote, locator) VALUES (?, ?, 'Observed text', 'paragraph 3')",
        (workspace, item),
    ).lastrowid
    db.commit()
    return db, workspace, item, evidence


def test_claims_explicitly_track_support_contradiction_and_mixed_evidence(tmp_path, monkeypatch):
    db, workspace, _item, evidence = prepared_db(tmp_path, monkeypatch)
    claim = create_claim(db, workspace, "The reported event occurred", origin="extracted")
    assert claim.verification_status == "unresolved"
    link_claim_evidence(db, claim.id, evidence, "support", rationale="The quote states it directly.")
    assert refresh_verification_status(db, claim.id) == "supported_by_evidence"

    second = db.execute(
        "INSERT INTO evidence_fragments(workspace_id, item_id, quote, locator) VALUES (?, ?, 'A conflicting account', 'paragraph 8')",
        (workspace, _item),
    ).lastrowid
    link_claim_evidence(db, claim.id, second, "contradict", relation_type="context")
    assert db.execute("SELECT verification_status FROM claims WHERE id = ?", (claim.id,)).fetchone()[0] == "mixed_evidence"
    links = claim_evidence(db, claim.id)
    assert [link["stance"] for link in links] == ["support", "contradict"]


def test_exact_evidence_location_preserves_structured_offsets_and_hash(tmp_path, monkeypatch):
    db, _workspace, _item, evidence = prepared_db(tmp_path, monkeypatch)
    location = create_evidence_location(
        db,
        evidence,
        "document_range",
        line_start=10,
        line_end=12,
        char_start=100,
        char_end=138,
        page=2,
        paragraph=3,
        json_path="$.records[4].description",
        region={"x": 0.1, "y": 0.2, "width": 0.3, "height": 0.4},
    )
    assert location.locator_hash
    stored = get_evidence_location(db, evidence)
    assert stored is not None
    assert stored.to_dict()["line_start"] == 10
    assert stored.to_dict()["region"] == {"height": 0.4, "width": 0.3, "x": 0.1, "y": 0.2}
    second = create_evidence_location(db, evidence, "timestamp", timestamp_start=12.5, timestamp_end=18.0)
    assert second.id != location.id
    assert [row.locator_type for row in list_evidence_locations(db, evidence)] == ["document_range", "timestamp"]
    with pytest.raises(ValueError, match="must not be greater"):
        create_evidence_location(db, evidence, "text", line_start=3, line_end=1)


def test_schema_migration_removes_legacy_evidence_location_uniqueness(tmp_path, monkeypatch):
    database = tmp_path / "legacy.sqlite3"
    monkeypatch.setattr("app.db.DATABASE_PATH", database)
    legacy = sqlite3.connect(database)
    legacy.execute("CREATE TABLE evidence_locations (id INTEGER PRIMARY KEY, evidence_id INTEGER NOT NULL UNIQUE, locator_type TEXT NOT NULL)")
    legacy.execute("CREATE TABLE schema_migrations (version INTEGER PRIMARY KEY, applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)")
    legacy.commit()
    legacy.close()
    init_db()
    db = sqlite3.connect(database)
    indexes = db.execute("PRAGMA index_list(evidence_locations)").fetchall()
    assert not any(index[2] for index in indexes)


def test_annotations_are_workspace_scoped_and_targeted(tmp_path, monkeypatch):
    db, workspace, item, evidence = prepared_db(tmp_path, monkeypatch)
    claim = create_claim(db, workspace, "A claim")
    annotation = add_annotation(db, workspace, "claim", claim.id, "Needs independent confirmation", annotation_type="question")
    add_annotation(db, workspace, "evidence", evidence, "Retain the original wording", annotation_type="note")
    add_annotation(db, workspace, "item", item, "Review source lineage", annotation_type="decision")
    assert annotation["target_type"] == "claim"
    assert [row["target_type"] for row in list_annotations(db, workspace)] == ["claim", "evidence", "item"]
    with pytest.raises(ValueError, match="annotation body"):
        add_annotation(db, workspace, "item", item, "   ")
