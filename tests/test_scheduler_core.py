import sqlite3
from datetime import datetime, timezone

import pytest

from app.services.scheduler_core import (
    SchedulerStore,
    ScheduledJob,
    apply_decision,
    evaluate_due,
    stable_job_id,
)


BASE = datetime(2027, 1, 1, 12, 0, tzinfo=timezone.utc)


def test_stable_job_ids_are_sqlite_friendly_and_deterministic():
    first = stable_job_id("workspace", "42:ingest")
    second = stable_job_id("workspace", "42:ingest")
    other = stable_job_id("workspace", "43:ingest")

    assert first == second
    assert first != other
    assert len(first) == 36
    assert all(character in "0123456789abcdef-" for character in first)

    with pytest.raises(ValueError):
        stable_job_id("", "key")


def test_future_job_is_not_due():
    job = ScheduledJob.interval(
        namespace="source",
        key="example",
        name="Example source",
        first_run_at=BASE + __import__("datetime").timedelta(minutes=5),
        interval_seconds=60,
    )

    decision = evaluate_due(job, BASE)

    assert decision.status == "not_due"
    assert decision.due is False
    assert decision.next_run_at == BASE + __import__("datetime").timedelta(minutes=5)


def test_run_once_coalesces_overdue_interval_runs_and_advances_schedule():
    job = ScheduledJob.interval(
        namespace="source",
        key="example",
        name="Example source",
        first_run_at=BASE - __import__("datetime").timedelta(minutes=3),
        interval_seconds=60,
        misfire_policy="run_once",
        misfire_grace_seconds=300,
    )

    decision = evaluate_due(job, BASE)

    assert decision.status == "due"
    assert len(decision.scheduled_runs) == 1
    assert decision.dropped_runs == 3
    assert decision.next_run_at == BASE + __import__("datetime").timedelta(minutes=1)


def test_catch_up_is_bounded_and_drops_runs_outside_grace():
    job = ScheduledJob.interval(
        namespace="source",
        key="example",
        name="Example source",
        first_run_at=BASE - __import__("datetime").timedelta(minutes=10),
        interval_seconds=60,
        misfire_policy="catch_up",
        misfire_grace_seconds=180,
        max_catch_up=2,
    )

    decision = evaluate_due(job, BASE)

    assert decision.status == "due"
    assert len(decision.scheduled_runs) == 2
    assert decision.scheduled_runs == (
        BASE - __import__("datetime").timedelta(minutes=1),
        BASE,
    )
    assert decision.dropped_runs == 9


def test_skip_policy_advances_without_running_misfired_occurrences():
    job = ScheduledJob.interval(
        namespace="source",
        key="example",
        name="Example source",
        first_run_at=BASE - __import__("datetime").timedelta(minutes=2),
        interval_seconds=60,
        misfire_policy="skip",
        misfire_grace_seconds=300,
    )

    decision = evaluate_due(job, BASE)

    assert decision.status == "skipped"
    assert decision.due is False
    assert decision.dropped_runs == 3
    assert decision.next_run_at == BASE + __import__("datetime").timedelta(minutes=1)


def test_one_time_job_expires_or_runs_once():
    expired = ScheduledJob.once(
        namespace="report",
        key="old",
        name="Old report",
        run_at=BASE - __import__("datetime").timedelta(minutes=10),
        misfire_grace_seconds=60,
    )
    current = ScheduledJob.once(
        namespace="report",
        key="current",
        name="Current report",
        run_at=BASE,
    )

    assert evaluate_due(expired, BASE).status == "misfired"
    current_decision = evaluate_due(current, BASE)
    assert current_decision.status == "due"
    assert current_decision.scheduled_runs == (BASE,)
    assert current_decision.next_run_at is None


def test_apply_decision_updates_state_and_disables_completed_once_job():
    job = ScheduledJob.once(
        namespace="report",
        key="current",
        name="Current report",
        run_at=BASE,
        payload={"workspace_id": 7},
    )
    decision = evaluate_due(job, BASE)
    updated = apply_decision(job, decision, completed_at=BASE)

    assert updated.enabled is False
    assert updated.last_status == "completed"
    assert updated.last_run_at == BASE
    assert updated.run_count == 1
    assert updated.payload == {"workspace_id": 7}


def test_sqlite_store_persists_stable_job_records_and_due_order():
    connection = sqlite3.connect(":memory:")
    store = SchedulerStore(connection)
    store.initialize()
    late = ScheduledJob.once(namespace="jobs", key="late", name="Late", run_at=BASE)
    future = ScheduledJob.once(namespace="jobs", key="future", name="Future", run_at=BASE + __import__("datetime").timedelta(hours=1))
    store.upsert(late, now=BASE)
    store.upsert(future, now=BASE)

    assert store.get(late.job_id) == late
    assert [job.job_id for job in store.due(BASE)] == [late.job_id]
    assert len(store.list()) == 2

    updated = apply_decision(late, evaluate_due(late, BASE), completed_at=BASE)
    store.upsert(updated, now=BASE)
    persisted = store.get(late.job_id)
    assert persisted is not None
    assert persisted.enabled is False
    assert persisted.run_count == 1
    assert store.delete(future.job_id) is True
    assert store.delete(future.job_id) is False


def test_invalid_job_policy_and_schedule_fail_before_persistence():
    with pytest.raises(ValueError, match="misfire policy"):
        ScheduledJob.once(
            namespace="jobs",
            key="bad",
            name="Bad",
            run_at=BASE,
            misfire_policy="unknown",
        )
    with pytest.raises(ValueError, match="interval_seconds"):
        ScheduledJob.interval(
            namespace="jobs",
            key="bad",
            name="Bad",
            first_run_at=BASE,
            interval_seconds=0,
        )

