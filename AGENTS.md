# Synoptic Agent Instructions

## Required workflow

For every future Synoptic task:

1. Read the repository documentation and current implementation before changing code.
2. Work in large, end-to-end batches rather than small or superficial patches.
3. Use available agents in parallel for clearly disjoint implementation or verification tasks.
4. Integrate agent work into the shared checkout; do not leave useful work isolated or merely reported.
5. Run the complete relevant test suite and production build before reporting completion.
6. Synchronize only verified changes to the repository.
7. Do not claim a feature is complete when it is only a design, stub, mock, or partial implementation.

## Source collection rule

Enabled sources are independent inputs. Synoptic must collect all enabled sources in the same run, preserve each source's provenance and health, and record failures individually. One source must never silently substitute for, suppress, or be presented as another source.

## Product constraints

- Follow the repository documentation as the authority for architecture and scope.
- Keep the free-first baseline fully useful without paid providers or mandatory API keys.
- Preserve original evidence and make derived transformations explicit.
- Keep the deployment lightweight and suitable for a headless server.
- Do not add a provider, country, or editorial viewpoint as an unexplained global truth.

## Roadmap authority

For product scope, implementation order, dependencies, phase status, and completion gates, use [ROADMAP.md](ROADMAP.md). All future Synoptic work must reconcile against that file before implementation and update it when status changes.

## Mandatory phase execution lock

Synoptic work is strictly phase-sequential and completion-locked.

1. Exactly one roadmap phase may be active at a time.
2. Multiple work items may proceed in parallel inside the active phase when their scopes are compatible and their changes are coordinated.
3. No feature, research branch, refactor, UI task, connector, integration, cleanup, or work item belonging to a later phase may start before the active phase is fully complete.
4. Work may move between tasks inside the active phase, but it may not jump to another phase.
5. “Mostly done,” “working foundation,” “implemented enough,” “will finish later,” or a passing happy-path test is not completion.
6. Every work item inside the active phase must reach 100% completion, or be explicitly resolved as out of scope, rejected, or blocked with a documented decision, before the phase can close.
7. The active phase must be updated with its exact status, completed items, remaining items, evidence, and blockers.
8. If work in the active phase cannot be finished, the phase remains active. No later phase begins.
9. Context switching is allowed among tasks within the active phase and for verification or repairs that directly support that phase.
10. A later phase cannot begin until every in-scope item in the current phase and its phase gate are closed in ROADMAP.md and supported by repository evidence.
11. Every touched file must be left in a complete, tested, documented state. Temporary scaffolding, placeholder behavior, dead controls, TODO-only implementations, and knowingly partial migrations are not acceptable completion.
12. If later changes invalidate a previously closed item or phase, that item or phase is immediately reopened and the phase sequence stops until it is repaired.
13. Agents, contributors, and the primary operator follow the same phase lock. No person or agent may bypass it by starting a later-phase branch of work.
14. Before starting work in a phase, record the phase scope, work items, dependencies, acceptance criteria, and evidence plan in ROADMAP.md.
15. Before closing a phase, run the complete phase test/build/qualification set and record results in ROADMAP.md and PLATFORM_IMPLEMENTATION_LEDGER.md.
16. The only permitted exception is a directly necessary blocker fix, security emergency, or repository-integrity repair. The exception must be recorded, must not expand scope, and the current phase remains the only active phase.

### Definition of 100% complete

A work item is 100% complete only when:

- the requested behavior exists end to end;
- all in-scope success, failure, stale, empty, unavailable, retry, cancellation, and recovery paths work;
- data migrations and backward compatibility are handled;
- backend, frontend, API, CLI, voice, job, and integration surfaces in scope use the same canonical implementation;
- required unit, integration, end-to-end, security, and regression tests pass;
- production build and deployment qualification pass;
- documentation and status records match the code;
- licensing, privacy, security, and source-provenance requirements pass;
- no known in-scope TODO, stub, mock, dead path, placeholder, or deferred subtask remains;
- the item can be closed without an immediate follow-up repair batch.

A phase is 100% complete only when every in-scope work item satisfies this definition, all phase acceptance criteria pass, the phase gate is closed, and no known phase-level work remains.

If any condition is false, the item or phase is Partial or Blocked, not Implemented, and the phase lock remains in place.

### Required phase handoff record

Before a completed phase releases the lock, record:

- phase and gate IDs;
- exact scope delivered;
- every work item and its final status;
- files and services changed;
- migrations;
- tests and commands run;
- build/deployment results;
- security/licensing checks;
- known limitations and explicit out-of-scope decisions;
- evidence that no in-scope work remains;
- the single next phase that may begin.
