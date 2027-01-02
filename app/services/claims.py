"""Deterministic claims, annotations, and evidence verification helpers.

The helpers operate on an existing SQLite connection and deliberately do not
decide whether a claim is true.  A claim's verification status is only a
summary of explicitly linked evidence stances; the links and their exact
locations remain inspectable.
"""

from __future__ import annotations

import hashlib
import json
import sqlite3
from dataclasses import dataclass
from typing import Any, Mapping


CLAIM_STATUSES = {"open", "reviewed", "archived"}
VERIFICATION_STATUSES = {
    "unresolved",
    "supported_by_evidence",
    "contradicted_by_evidence",
    "mixed_evidence",
}
ORIGINS = {"user", "extracted", "inferred", "model_generated"}
STANCES = {"support", "contradict", "neutral"}
RELATION_TYPES = {"direct", "derived", "context"}
TARGET_TYPES = {"claim", "evidence", "item"}
ANNOTATION_TYPES = {"note", "highlight", "question", "decision", "correction"}


def _row_dict(row: sqlite3.Row | Mapping[str, Any]) -> dict[str, Any]:
    return dict(row)


def _require(value: Any, allowed: set[str], field: str) -> str:
    value = str(value)
    if value not in allowed:
        raise ValueError(f"invalid {field}: {value}")
    return value


def _check_probability(value: float | None) -> float | None:
    if value is not None and not 0 <= float(value) <= 1:
        raise ValueError("confidence must be between 0 and 1")
    return None if value is None else float(value)


def _exists(db: sqlite3.Connection, query: str, params: tuple[Any, ...], label: str) -> None:
    if db.execute(query, params).fetchone() is None:
        raise ValueError(f"{label} not found")


@dataclass(frozen=True)
class Claim:
    id: int
    workspace_id: int
    statement: str
    status: str
    verification_status: str
    origin: str
    confidence: float | None
    notes: str
    created_at: str
    updated_at: str

    def to_dict(self) -> dict[str, Any]:
        return self.__dict__.copy()


@dataclass(frozen=True)
class EvidenceLocation:
    id: int
    evidence_id: int
    locator_type: str
    line_start: int | None = None
    line_end: int | None = None
    char_start: int | None = None
    char_end: int | None = None
    byte_start: int | None = None
    byte_end: int | None = None
    paragraph: int | None = None
    page: int | None = None
    slide: int | None = None
    row_start: int | None = None
    row_end: int | None = None
    column_start: int | None = None
    column_end: int | None = None
    frame_start: int | None = None
    frame_end: int | None = None
    timestamp_start: float | None = None
    timestamp_end: float | None = None
    json_path: str | None = None
    region_json: str | None = None
    locator_hash: str | None = None
    created_at: str | None = None

    def to_dict(self) -> dict[str, Any]:
        result = self.__dict__.copy()
        if self.region_json:
            try:
                result["region"] = json.loads(self.region_json)
            except json.JSONDecodeError:
                result["region"] = self.region_json
        result.pop("region_json", None)
        return result


def create_claim(
    db: sqlite3.Connection,
    workspace_id: int,
    statement: str,
    *,
    status: str = "open",
    origin: str = "user",
    confidence: float | None = None,
    notes: str = "",
) -> Claim:
    statement = str(statement).strip()
    if not statement:
        raise ValueError("statement must not be empty")
    status = _require(status, CLAIM_STATUSES, "status")
    origin = _require(origin, ORIGINS, "origin")
    confidence = _check_probability(confidence)
    _exists(db, "SELECT 1 FROM workspaces WHERE id = ?", (workspace_id,), "workspace")
    cursor = db.execute(
        """INSERT INTO claims(workspace_id, statement, status, origin, confidence, notes)
           VALUES (?, ?, ?, ?, ?, ?)""",
        (workspace_id, statement, status, origin, confidence, notes),
    )
    row = db.execute("SELECT * FROM claims WHERE id = ?", (cursor.lastrowid,)).fetchone()
    return Claim(**_row_dict(row))


def get_claim(db: sqlite3.Connection, claim_id: int) -> Claim:
    row = db.execute("SELECT * FROM claims WHERE id = ?", (claim_id,)).fetchone()
    if row is None:
        raise ValueError("claim not found")
    return Claim(**_row_dict(row))


def list_claims(db: sqlite3.Connection, workspace_id: int) -> list[Claim]:
    return [
        Claim(**_row_dict(row))
        for row in db.execute(
            "SELECT * FROM claims WHERE workspace_id = ? ORDER BY updated_at DESC, id DESC",
            (workspace_id,),
        )
    ]


def update_claim_status(db: sqlite3.Connection, claim_id: int, status: str) -> Claim:
    status = _require(status, CLAIM_STATUSES, "status")
    _exists(db, "SELECT 1 FROM claims WHERE id = ?", (claim_id,), "claim")
    db.execute("UPDATE claims SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?", (status, claim_id))
    return get_claim(db, claim_id)


def create_evidence_location(
    db: sqlite3.Connection,
    evidence_id: int,
    locator_type: str,
    **location: Any,
) -> EvidenceLocation:
    _exists(db, "SELECT 1 FROM evidence_fragments WHERE id = ?", (evidence_id,), "evidence")
    locator_type = str(locator_type).strip()
    if not locator_type:
        raise ValueError("locator_type must not be empty")
    allowed = {
        "line_start", "line_end", "char_start", "char_end", "byte_start", "byte_end",
        "paragraph", "page", "slide", "row_start", "row_end", "column_start", "column_end",
        "frame_start", "frame_end", "timestamp_start", "timestamp_end", "json_path", "region", "region_json",
    }
    unknown = set(location) - allowed
    if unknown:
        raise ValueError(f"unknown evidence location fields: {', '.join(sorted(unknown))}")
    if "region" in location:
        location["region_json"] = json.dumps(location.pop("region"), sort_keys=True, separators=(",", ":"))
    for pair in (("line_start", "line_end"), ("char_start", "char_end"), ("byte_start", "byte_end"),
                 ("row_start", "row_end"), ("column_start", "column_end"), ("frame_start", "frame_end"),
                 ("timestamp_start", "timestamp_end")):
        start, end = location.get(pair[0]), location.get(pair[1])
        if start is not None and end is not None and float(start) > float(end):
            raise ValueError(f"{pair[0]} must not be greater than {pair[1]}")
    if "region_json" in location and not isinstance(location["region_json"], str):
        location["region_json"] = json.dumps(location["region_json"], sort_keys=True, separators=(",", ":"))
    canonical = json.dumps({"locator_type": locator_type, **location}, sort_keys=True, default=str, separators=(",", ":"))
    columns = ["evidence_id", "locator_type", *location.keys(), "locator_hash"]
    values = [evidence_id, locator_type, *location.values(), hashlib.sha256(canonical.encode()).hexdigest()]
    placeholders = ", ".join("?" for _ in columns)
    cursor = db.execute(
        f"INSERT INTO evidence_locations ({', '.join(columns)}) VALUES ({placeholders})",
        values,
    )
    row = db.execute("SELECT * FROM evidence_locations WHERE id = ?", (cursor.lastrowid,)).fetchone()
    return EvidenceLocation(**_row_dict(row))


def get_evidence_location(db: sqlite3.Connection, evidence_id: int) -> EvidenceLocation | None:
    row = db.execute("SELECT * FROM evidence_locations WHERE evidence_id = ?", (evidence_id,)).fetchone()
    return None if row is None else EvidenceLocation(**_row_dict(row))


def list_evidence_locations(db: sqlite3.Connection, evidence_id: int) -> list[EvidenceLocation]:
    return [
        EvidenceLocation(**_row_dict(row))
        for row in db.execute(
            "SELECT * FROM evidence_locations WHERE evidence_id = ? ORDER BY id",
            (evidence_id,),
        )
    ]


def link_claim_evidence(
    db: sqlite3.Connection,
    claim_id: int,
    evidence_id: int,
    stance: str,
    *,
    relation_type: str = "direct",
    rationale: str = "",
    confidence: float | None = None,
) -> dict[str, Any]:
    stance = _require(stance, STANCES, "stance")
    relation_type = _require(relation_type, RELATION_TYPES, "relation_type")
    confidence = _check_probability(confidence)
    claim = get_claim(db, claim_id)
    _exists(db, "SELECT 1 FROM evidence_fragments WHERE id = ? AND workspace_id = ?", (evidence_id, claim.workspace_id), "evidence")
    db.execute(
        """INSERT INTO claim_evidence(claim_id, evidence_id, stance, relation_type, rationale, confidence)
           VALUES (?, ?, ?, ?, ?, ?)
           ON CONFLICT(claim_id, evidence_id) DO UPDATE SET
             stance = excluded.stance, relation_type = excluded.relation_type,
             rationale = excluded.rationale, confidence = excluded.confidence""",
        (claim_id, evidence_id, stance, relation_type, rationale, confidence),
    )
    refresh_verification_status(db, claim_id)
    row = db.execute("SELECT * FROM claim_evidence WHERE claim_id = ? AND evidence_id = ?", (claim_id, evidence_id)).fetchone()
    return _row_dict(row)


def refresh_verification_status(db: sqlite3.Connection, claim_id: int) -> str:
    _exists(db, "SELECT 1 FROM claims WHERE id = ?", (claim_id,), "claim")
    stances = {row[0] for row in db.execute("SELECT stance FROM claim_evidence WHERE claim_id = ?", (claim_id,))}
    if "support" in stances and "contradict" in stances:
        status = "mixed_evidence"
    elif "support" in stances:
        status = "supported_by_evidence"
    elif "contradict" in stances:
        status = "contradicted_by_evidence"
    else:
        status = "unresolved"
    db.execute("UPDATE claims SET verification_status = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?", (status, claim_id))
    return status


def claim_evidence(db: sqlite3.Connection, claim_id: int) -> list[dict[str, Any]]:
    return [
        _row_dict(row)
        for row in db.execute(
            """SELECT ce.*, ef.quote, ef.locator, ef.evidence_type, ef.locator_type AS fragment_locator_type,
                      ef.source_url, ef.item_id, el.id AS location_id, el.locator_type AS exact_locator_type,
                      el.line_start, el.line_end, el.char_start, el.char_end, el.byte_start, el.byte_end,
                      el.page, el.paragraph, el.slide, el.row_start, el.row_end, el.column_start, el.column_end,
                      el.frame_start, el.frame_end, el.timestamp_start AS exact_timestamp_start,
                      el.timestamp_end AS exact_timestamp_end, el.json_path, el.region_json, el.locator_hash
               FROM claim_evidence ce
               JOIN evidence_fragments ef ON ef.id = ce.evidence_id
               LEFT JOIN evidence_locations el ON el.evidence_id = ef.id
               WHERE ce.claim_id = ? ORDER BY ce.id""",
            (claim_id,),
        )
    ]


def add_annotation(
    db: sqlite3.Connection,
    workspace_id: int,
    target_type: str,
    target_id: int,
    body: str,
    *,
    annotation_type: str = "note",
) -> dict[str, Any]:
    target_type = _require(target_type, TARGET_TYPES, "target_type")
    annotation_type = _require(annotation_type, ANNOTATION_TYPES, "annotation_type")
    body = str(body).strip()
    if not body:
        raise ValueError("annotation body must not be empty")
    _exists(db, "SELECT 1 FROM workspaces WHERE id = ?", (workspace_id,), "workspace")
    table = {"claim": "claims", "evidence": "evidence_fragments", "item": "items"}[target_type]
    _exists(db, f"SELECT 1 FROM {table} WHERE id = ? AND workspace_id = ?", (target_id, workspace_id), target_type)
    cursor = db.execute(
        """INSERT INTO annotations(workspace_id, target_type, target_id, annotation_type, body)
           VALUES (?, ?, ?, ?, ?)""",
        (workspace_id, target_type, target_id, annotation_type, body),
    )
    return _row_dict(db.execute("SELECT * FROM annotations WHERE id = ?", (cursor.lastrowid,)).fetchone())


def list_annotations(db: sqlite3.Connection, workspace_id: int, *, target_type: str | None = None, target_id: int | None = None) -> list[dict[str, Any]]:
    query = "SELECT * FROM annotations WHERE workspace_id = ?"
    params: list[Any] = [workspace_id]
    if target_type is not None:
        target_type = _require(target_type, TARGET_TYPES, "target_type")
        query += " AND target_type = ?"
        params.append(target_type)
    if target_id is not None:
        query += " AND target_id = ?"
        params.append(target_id)
    query += " ORDER BY created_at, id"
    return [_row_dict(row) for row in db.execute(query, params)]
