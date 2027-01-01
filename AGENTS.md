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

## Mandatory execution lock

Synoptic work is strictly sequential and completion-locked.

1. Only one roadmap work item may be active at a time.
2. No new feature, phase, research branch, refactor, UI task, connector, integration, or cleanup may start while the active item is incomplete.
3. “Mostly done,” “working foundation,” “implemented enough,” “will finish later,” or a passing happy-path test is not completion.
4. An item is complete only when every acceptance criterion, dependency, failure path, migration, test, build, documentation, security, licensing, and deployment requirement defined for its scope is satisfied.
5. The active item must be updated with its exact status, remaining work, evidence, and blockers before any work stops.
6. If the item cannot be finished, work stops. The unfinished item remains active and no unrelated work begins.
7. Context switching is allowed only to finish or verify the active item, or to repair a regression that blocks it.
8. A later phase cannot begin until the current item and its phase gate are closed in ROADMAP.md and supported by repository evidence.
9. Every touched file must be left in a complete, tested, documented state. Temporary scaffolding, placeholder behavior, dead controls, TODO-only implementations, and knowingly partial migrations are not acceptable completion.
10. If later changes invalidate a previously closed item, that item is immediately reopened and must be repaired before new work starts.
11. Agents, contributors, and the primary operator follow the same lock. No person or agent may bypass it by starting a separate branch of work.
12. Before starting any item, record its scope, dependencies, acceptance criteria, and evidence plan in ROADMAP.md.
13. Before declaring completion, run the relevant complete test/build/qualification set and record the results in ROADMAP.md and PLATFORM_IMPLEMENTATION_LEDGER.md.
14. The only permitted exception is a directly necessary blocker fix, security emergency, or repository-integrity repair. That exception must be recorded, must not expand scope, and the original active item remains the only planned work.

### Definition of 100% complete

A roadmap item is 100% complete only when:

- the requested behavior exists end to end;
- all in-scope success, failure, stale, empty, unavailable, retry, cancellation, and recovery paths work;
- data migrations and backward compatibility are handled;
- backend, frontend, API, CLI, voice, job, and integration surfaces in scope are wired to the same canonical implementation;
- unit, integration, end-to-end, security, and regression tests required by the item pass;
- production build and deployment qualification pass;
- documentation and status records match the code;
- licensing, privacy, security, and source-provenance requirements pass;
- no known in-scope TODO, stub, mock, dead path, placeholder, or deferred subtask remains;
- the item can be closed without an immediate follow-up repair batch.

If any condition is false, the item is Partial or Blocked, not Implemented, and the execution lock remains in place.

### Required handoff record

Before a completed item can release the lock, record:

- roadmap item ID;
- exact scope delivered;
- files and services changed;
- migrations;
- tests and commands run;
- build/deployment results;
- security/licensing checks;
- known limitations, if any;
- explicit statement that no in-scope work remains;
- next item only after closure.
