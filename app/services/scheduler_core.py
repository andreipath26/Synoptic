"""Standalone SQLite-friendly scheduling policy primitives.

This module intentionally does not start a thread, create an asyncio task, or
depend on FastAPI.  It provides the durable job record, deterministic job IDs,
SQLite persistence, and pure due/misfire decisions that an API or worker can
call later.

Supported schedule kinds are deliberately explicit:

* ``once``: one execution at ``run_at``;
* ``interval``: fixed UTC interval executions.

Cron parsing and job execution belong to a separate integration layer.  This
module must remain inspectable and safe to use from a headless SQLite process.
"""

from __future__ import annotations

import json
import math
import sqlite3
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from typing import Any, Iterable, Mapping


JOB_NAMESPACE = uuid.UUID("6f2d10c4-5c45-4b6a-9b9d-4c1b6a9c2f77")
MISFIRE_POLICIES = {"skip", "run_once", "catch_up"}
SCHEDULE_KINDS = {"once", "interval"}


def stable_job_id(namespace: str, key: str) -> str:
    """Return the same SQLite TEXT ID for the same logical job identity."""

    namespace = namespace.strip()
    key = key.strip()
    if not namespace or not key:
        raise ValueError("job namespace and key must not be empty")
    return str(uuid.uuid5(JOB_NAMESPACE, f"{namespace}\x1f{key}"))


def _utc(value: datetime) -> datetime:
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc)


def _parse_time(value: str | None) -> datetime | None:
    if not value:
        return None
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return _utc(parsed)


def _time_text(value: datetime | None) -> str | None:
    return _utc(value).isoformat() if value is not None else None


@dataclass(frozen=True)
class ScheduledJob:
    """A durable job definition with no executable code or opaque callback."""

    job_id: str
    name: str
    schedule_kind: str
    next_run_at: datetime | None
    interval_seconds: int | None = None
    run_at: datetime | None = None
    payload: Mapping[str, Any] = field(default_factory=dict)
    enabled: bool = True
    misfire_policy: str = "run_once"
    misfire_grace_seconds: int = 300
    max_catch_up: int = 1
    last_status: str | None = None
    last_run_at: datetime | None = None
    run_count: int = 0

    def __post_init__(self) -> None:
        if not self.job_id.strip():
            raise ValueError("job_id must not be empty")
        if not self.name.strip():
            raise ValueError("job name must not be empty")
        if self.schedule_kind not in SCHEDULE_KINDS:
            raise ValueError(f"unsupported schedule kind: {self.schedule_kind}")
        if self.misfire_policy not in MISFIRE_POLICIES:
            raise ValueError(f"unsupported misfire policy: {self.misfire_policy}")
        if self.misfire_grace_seconds < 0:
            raise ValueError("misfire_grace_seconds must be non-negative")
        if self.max_catch_up < 1:
            raise ValueError("max_catch_up must be at least 1")
        if self.run_count < 0:
            raise ValueError("run_count must be non-negative")
        if self.schedule_kind == "interval" and (self.interval_seconds is None or self.interval_seconds < 1):
            raise ValueError("interval jobs require interval_seconds >= 1")
        if self.schedule_kind == "once" and self.interval_seconds is not None:
            raise ValueError("once jobs must not define interval_seconds")
        if self.next_run_at is None and not (self.schedule_kind == "once" and not self.enabled):
            raise ValueError("enabled jobs require next_run_at")
        if self.schedule_kind == "once" and self.run_at is None:
            raise ValueError("once jobs require run_at")

    @classmethod
    def interval(
        cls,
        *,
        namespace: str,
        key: str,
        name: str,
        first_run_at: datetime,
        interval_seconds: int,
        payload: Mapping[str, Any] | None = None,
        misfire_policy: str = "run_once",
        misfire_grace_seconds: int = 300,
        max_catch_up: int = 1,
    ) -> "ScheduledJob":
        return cls(
            job_id=stable_job_id(namespace, key),
            name=name,
            schedule_kind="interval",
            next_run_at=_utc(first_run_at),
            interval_seconds=interval_seconds,
            payload=dict(payload or {}),
            misfire_policy=misfire_policy,
            misfire_grace_seconds=misfire_grace_seconds,
            max_catch_up=max_catch_up,
        )

    @classmethod
    def once(
        cls,
        *,
        namespace: str,
        key: str,
        name: str,
        run_at: datetime,
        payload: Mapping[str, Any] | None = None,
        misfire_policy: str = "run_once",
        misfire_grace_seconds: int = 300,
    ) -> "ScheduledJob":
        timestamp = _utc(run_at)
        return cls(
            job_id=stable_job_id(namespace, key),
            name=name,
            schedule_kind="once",
            next_run_at=timestamp,
            run_at=timestamp,
            payload=dict(payload or {}),
            misfire_policy=misfire_policy,
            misfire_grace_seconds=misfire_grace_seconds,
        )


@dataclass(frozen=True)
class DueDecision:
    job_id: str
    status: str
    scheduled_runs: tuple[datetime, ...]
    dropped_runs: int
    next_run_at: datetime | None
    reason: str

    @property
    def due(self) -> bool:
        return bool(self.scheduled_runs)

    def to_dict(self) -> dict[str, Any]:
        return {
            "job_id": self.job_id,
            "status": self.status,
            "due": self.due,
            "scheduled_runs": [_time_text(value) for value in self.scheduled_runs],
            "dropped_runs": self.dropped_runs,
            "next_run_at": _time_text(self.next_run_at),
            "reason": self.reason,
        }


def _advance_interval(job: ScheduledJob, now: datetime) -> datetime:
    assert job.next_run_at is not None
    assert job.interval_seconds is not None
    start = _utc(job.next_run_at)
    current = _utc(now)
    elapsed = (current - start).total_seconds()
    steps = max(1, math.floor(elapsed / job.interval_seconds) + 1)
    return start + timedelta(seconds=steps * job.interval_seconds)


def evaluate_due(job: ScheduledJob, now: datetime) -> DueDecision:
    """Evaluate one job without mutating it.

    ``run_once`` coalesces overdue interval occurrences into one run.
    ``catch_up`` returns each occurrence still inside the grace window, capped
    by ``max_catch_up``.  ``skip`` advances past overdue occurrences without a
    run.  Any occurrence older than the grace window is a misfire and is
    dropped for all policies.
    """

    current = _utc(now)
    if not job.enabled:
        return DueDecision(job.job_id, "disabled", (), 0, job.next_run_at, "job is disabled")
    assert job.next_run_at is not None
    scheduled = _utc(job.next_run_at)
    if scheduled > current:
        return DueDecision(job.job_id, "not_due", (), 0, scheduled, "next run is in the future")

    if job.schedule_kind == "once":
        late_seconds = max(0.0, (current - scheduled).total_seconds())
        if late_seconds > job.misfire_grace_seconds:
            return DueDecision(job.job_id, "misfired", (), 1, None, "one-time run exceeded misfire grace")
        if job.misfire_policy == "skip" and late_seconds > 0:
            return DueDecision(job.job_id, "skipped", (), 1, None, "one-time run was late and policy is skip")
        return DueDecision(job.job_id, "due", (scheduled,), 0, None, "one-time run is due")

    assert job.interval_seconds is not None
    occurrence_count = max(1, math.floor((current - scheduled).total_seconds() / job.interval_seconds) + 1)
    occurrences = [scheduled + timedelta(seconds=index * job.interval_seconds) for index in range(occurrence_count)]
    eligible = [item for item in occurrences if (current - item).total_seconds() <= job.misfire_grace_seconds]
    dropped = len(occurrences) - len(eligible)
    next_run = _advance_interval(job, current)

    if job.misfire_policy == "skip":
        return DueDecision(job.job_id, "skipped", (), dropped + len(eligible), next_run, "interval occurrences skipped by policy")
    if not eligible:
        return DueDecision(job.job_id, "misfired", (), dropped, next_run, "all interval occurrences exceeded misfire grace")
    if job.misfire_policy == "run_once":
        return DueDecision(job.job_id, "due", (eligible[-1],), dropped + len(eligible) - 1, next_run, "overdue interval occurrences coalesced into one run")
    selected = tuple(eligible[-job.max_catch_up:])
    return DueDecision(
        job.job_id,
        "due",
        selected,
        dropped + len(eligible) - len(selected),
        next_run,
        "interval occurrences selected for bounded catch-up",
    )


def apply_decision(job: ScheduledJob, decision: DueDecision, *, completed_at: datetime | None = None) -> ScheduledJob:
    """Return the persisted job state after a scheduler decision."""

    if decision.job_id != job.job_id:
        raise ValueError("decision does not belong to job")
    if decision.status in {"not_due", "disabled"}:
        return job
    completed = _utc(completed_at or datetime.now(timezone.utc))
    status = "completed" if decision.due else decision.status
    return ScheduledJob(
        job_id=job.job_id,
        name=job.name,
        schedule_kind=job.schedule_kind,
        next_run_at=decision.next_run_at,
        interval_seconds=job.interval_seconds,
        run_at=job.run_at,
        payload=dict(job.payload),
        enabled=job.enabled and decision.next_run_at is not None,
        misfire_policy=job.misfire_policy,
        misfire_grace_seconds=job.misfire_grace_seconds,
        max_catch_up=job.max_catch_up,
        last_status=status,
        last_run_at=completed if decision.due else job.last_run_at,
        run_count=job.run_count + len(decision.scheduled_runs),
    )


SCHEMA = """
CREATE TABLE IF NOT EXISTS scheduled_jobs (
    job_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    schedule_kind TEXT NOT NULL,
    next_run_at TEXT,
    run_at TEXT,
    interval_seconds INTEGER,
    payload_json TEXT NOT NULL DEFAULT '{}',
    enabled INTEGER NOT NULL DEFAULT 1,
    misfire_policy TEXT NOT NULL DEFAULT 'run_once',
    misfire_grace_seconds INTEGER NOT NULL DEFAULT 300,
    max_catch_up INTEGER NOT NULL DEFAULT 1,
    last_status TEXT,
    last_run_at TEXT,
    run_count INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_scheduled_jobs_due
    ON scheduled_jobs(enabled, next_run_at);
"""


class SchedulerStore:
    """Small persistence adapter for a caller-owned SQLite connection."""

    def __init__(self, connection: sqlite3.Connection) -> None:
        self.connection = connection
        self.connection.row_factory = sqlite3.Row

    def initialize(self) -> None:
        self.connection.executescript(SCHEMA)
        self.connection.commit()

    def upsert(self, job: ScheduledJob, *, now: datetime | None = None) -> None:
        timestamp = _time_text(now or datetime.now(timezone.utc))
        self.connection.execute(
            """
            INSERT INTO scheduled_jobs(
                job_id, name, schedule_kind, next_run_at, run_at, interval_seconds,
                payload_json, enabled, misfire_policy, misfire_grace_seconds,
                max_catch_up, last_status, last_run_at, run_count, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(job_id) DO UPDATE SET
                name = excluded.name,
                schedule_kind = excluded.schedule_kind,
                next_run_at = excluded.next_run_at,
                run_at = excluded.run_at,
                interval_seconds = excluded.interval_seconds,
                payload_json = excluded.payload_json,
                enabled = excluded.enabled,
                misfire_policy = excluded.misfire_policy,
                misfire_grace_seconds = excluded.misfire_grace_seconds,
                max_catch_up = excluded.max_catch_up,
                last_status = excluded.last_status,
                last_run_at = excluded.last_run_at,
                run_count = excluded.run_count,
                updated_at = excluded.updated_at
            """,
            (
                job.job_id,
                job.name,
                job.schedule_kind,
                _time_text(job.next_run_at),
                _time_text(job.run_at),
                job.interval_seconds,
                json.dumps(dict(job.payload), ensure_ascii=False, sort_keys=True, separators=(",", ":")),
                int(job.enabled),
                job.misfire_policy,
                job.misfire_grace_seconds,
                job.max_catch_up,
                job.last_status,
                _time_text(job.last_run_at),
                job.run_count,
                timestamp,
                timestamp,
            ),
        )
        self.connection.commit()

    def get(self, job_id: str) -> ScheduledJob | None:
        row = self.connection.execute("SELECT * FROM scheduled_jobs WHERE job_id = ?", (job_id,)).fetchone()
        return _row_to_job(row) if row else None

    def list(self, *, enabled: bool | None = None) -> list[ScheduledJob]:
        if enabled is None:
            rows = self.connection.execute("SELECT * FROM scheduled_jobs ORDER BY job_id").fetchall()
        else:
            rows = self.connection.execute("SELECT * FROM scheduled_jobs WHERE enabled = ? ORDER BY job_id", (int(enabled),)).fetchall()
        return [_row_to_job(row) for row in rows]

    def due(self, now: datetime, *, limit: int = 100) -> list[ScheduledJob]:
        if limit < 1:
            raise ValueError("limit must be at least 1")
        rows = self.connection.execute(
            "SELECT * FROM scheduled_jobs WHERE enabled = 1 AND next_run_at <= ? ORDER BY next_run_at, job_id LIMIT ?",
            (_time_text(now), limit),
        ).fetchall()
        return [_row_to_job(row) for row in rows]

    def delete(self, job_id: str) -> bool:
        cursor = self.connection.execute("DELETE FROM scheduled_jobs WHERE job_id = ?", (job_id,))
        self.connection.commit()
        return cursor.rowcount > 0


def _row_to_job(row: sqlite3.Row) -> ScheduledJob:
    try:
        payload = json.loads(row["payload_json"])
    except (TypeError, ValueError):
        payload = {}
    if not isinstance(payload, dict):
        payload = {}
    return ScheduledJob(
        job_id=row["job_id"],
        name=row["name"],
        schedule_kind=row["schedule_kind"],
        next_run_at=_parse_time(row["next_run_at"]),
        interval_seconds=row["interval_seconds"],
        run_at=_parse_time(row["run_at"]),
        payload=payload,
        enabled=bool(row["enabled"]),
        misfire_policy=row["misfire_policy"],
        misfire_grace_seconds=row["misfire_grace_seconds"],
        max_catch_up=row["max_catch_up"],
        last_status=row["last_status"],
        last_run_at=_parse_time(row["last_run_at"]),
        run_count=row["run_count"],
    )

