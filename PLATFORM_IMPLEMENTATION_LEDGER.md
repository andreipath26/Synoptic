# Synoptic implementation ledger

Audit date: 2027-01-01

This ledger reconciles the repository documentation with the implementation in
the checkout. A capability is **Implemented** only when a real path is wired to
the application or API and has test or repeatable implementation evidence.

## Status vocabulary

- **Implemented** — working end to end for the stated scope.
- **Partial** — a real usable foundation exists, but the documented workflow is incomplete.
- **Planned** — documented requirement without a dependable implementation.

## Current platform baseline

| Area | Status | Evidence and boundary |
|---|---|---|
| Free-first deployment | Implemented | FastAPI runtime, lightweight frontend, Debian packaging scripts, Docker configuration, and headless operation are present. |
| Workspace CRUD | Implemented | Workspace create/list/update APIs and dashboard selection. |
| Independent source collection | Implemented | Each enabled source is collected independently; failures, retries, health, raw observations, and run results are recorded per source. |
| RSS/Atom collection | Implemented | Feed connector, normalisation, retries, provenance, and original links. |
| Webpage collection | Partial | Webpage collection exists; change monitoring, snapshots, and supersession are not complete. |
| Public JSON/GDELT collection | Partial | Real connectors exist; GDELT is only one connector and broad provider parity is incomplete. |
| Universal HTTP ingestion | Implemented | `auto`, JSON, CSV, XML, CAP, sitemap, text, and Markdown paths use `fetch_universal`; common JSON envelopes are normalised. |
| Local file import | Implemented | Multipart `/api/workspaces/{workspace_id}/imports/file` stores bounded uploads, hashes them, indexes items, and records source/raw/provenance links. |
| Document extraction | Partial | Text, Markdown, HTML, CSV, JSON, PDF, DOCX, and ODT paths exist. Optional parsers, archives, spreadsheets, presentations, and complete locator persistence remain incomplete. |
| Media ingestion | Partial | Remote/local audio/video metadata, MIME, duration where available, linked captions/transcripts, and timestamped caption observations exist. Speech-to-text, keyframes, and broad platform collectors do not. |
| OCR | Partial | Optional Tesseract image OCR is implemented and tested; automatic image discovery and persisted image-region evidence are not. |
| Source catalog | Implemented | Curated entries include family, role, modality, access, licensing, language, and coverage metadata. |
| Live source directories | Implemented | Registry search and source-directory APIs expose public directory records for inspection/addition. |
| Source health and ingestion runs | Implemented | Health, retries, scheduler state, failure history, raw observations, and run summaries are exposed. |
| Common source contract | Partial | Identity, modality, access, licensing, raw payload, items, provenance, and health exist; complete deletion/update semantics and plugin SDK do not. |
| Evidence-linked items | Implemented | URLs, hashes, raw observations, provenance, evidence fields, exact location records, claims, annotations, and API routes are tested; automatic parser-to-evidence creation remains a follow-up. |
| Search | Partial | SQLite FTS now supports source/language/country/date plus modality, observation type, evidence presence, evidence confidence, and entity filters; semantic, location, multilingual, and Boolean query workflows remain. |
| Deterministic analysis | Implemented | Clustering, explainable incident suggestions, entity extraction, aliases, normalized relationships, timeline rows, graph API, rebuild/list APIs, and tests exist. |
| Research packet | Partial | Research questions, search-backed packets, evidence, claims, annotations, support/contradiction links, verification status, and exact locations exist; reports and full project workflow remain. |
| Dashboard modes | Partial | Command Center, Research Desk, Modular World View, source management, file import, and API-backed views exist; documented mode workflows are incomplete. |

## Universal source and ingestion system

| Capability | Status | Boundary |
|---|---|---|
| RSS/Atom | Implemented | Feed connector and tests. |
| HTML/webpages/change monitoring | Partial | Collection exists; change detection and archival policy do not. |
| JSON/JSON-LD | Partial | JSON envelopes and JSON-LD media metadata exist; generic JSON-LD graph extraction does not. |
| XML/CAP | Implemented | Universal XML/CAP normalisation and tests. |
| CSV/spreadsheets | Partial | CSV exists; XLS/XLSX and range semantics do not. |
| Sitemaps/pagination | Partial | Sitemap extraction exists; general pagination traversal does not. |
| Press releases, documentation, blogs, newsletters, forums | Partial | Reachable feeds/pages work; dedicated discovery/classification connectors do not. |
| Public video/audio metadata | Partial | Generic remote/local media inspection works; platform-specific channel/playlist/radio collectors do not. |
| Captions/transcript segments | Partial | Linked WebVTT/SRT/plain transcript parsing creates timestamped observations; automatic platform transcript acquisition is incomplete. |
| Local speech-to-text | Planned | No dependable pipeline is wired. |
| Image pages/galleries/screenshots/OCR | Partial | Local optional Tesseract OCR exists; gallery discovery, screenshot capture, metadata, and region evidence do not. |
| PDF/office/Markdown/archives/spreadsheets/presentations | Partial | PDF, DOCX, ODT, Markdown, text, CSV, HTML, JSON exist; archives, XLS/XLSX, PPT/PPTX, and robust page/slide/sheet evidence do not. |
| GitHub/GitLab/Forgejo | Planned | No repository connector/event workflow. |
| Social/federated sources | Planned | No dependable connector set with terms/authentication/deletion handling. |
| Webhooks/calendars/tasks/observability/scripts | Planned | No common ingestion interfaces. |
| Local folders/mounted folders/bookmarks/notes/emails/submissions | Partial | Directory helper and single-file upload exist; the other integrations do not. |
| Live streams/telemetry | Partial | Metadata and timestamp-ready observations exist; continuous windowed collection does not. |
| Connector contract/plugin SDK | Partial | Connector result, raw payload, normalisation, health, provenance, and retries exist; stable third-party SDK/lifecycle/isolation do not. |

## Follow, research, incident, field, and idea workflows

| Capability | Status | Boundary |
|---|---|---|
| Follow configurations | Planned | Topics and refresh schedules exist, but reusable follow definitions with entities, locations, rules, alerts, and retention do not. |
| Research projects | Partial | Questions and packets exist; projects, annotations, claims, hypotheses, tasks, and reports do not. |
| Incident lifecycle | Planned | Items/clusters exist; incident state, chronology, corroboration, contradiction, and archive lifecycle do not. |
| Field mode | Planned | No distinct low-bandwidth/emergency workflow. |
| Idea mode | Planned | No concept/argument/proposal/terminology workflow. |
| Shared evidence across modes | Partial | Shared workspace items/raw observations/provenance provide a base; cross-mode workflows do not. |

## Evidence, verification, and knowledge graph

| Capability | Status | Boundary |
|---|---|---|
| Exact evidence locations | Partial | URL, file, page, paragraph, JSON path, CSV row, and media timestamp metadata are generated; automatic evidence-fragment persistence and slide/sheet/API/image-region locators are incomplete. |
| Source text/extraction/inference/model/user-note labels | Partial | Raw observations, transformations, provenance, and model-input policy exist; the full typed distinction does not. |
| Claims and claim/evidence links | Implemented | Claims service, persistence, REST creation/listing, evidence links, and tests. |
| Corroboration and contradiction | Implemented | Explicit support, contradiction, neutral stance, mixed-evidence status, rationale, and API-linked evidence. |
| Source history/change/supersession/staleness | Partial | Health timestamps, hashes, raw observations, and runs exist; history/supersession views do not. |
| Entity and knowledge graph | Implemented | Deterministic normalized entities, aliases, confidence, provenance, relationship normalization, graph endpoint, and tests exist; translation/history remain. |
| Event clustering | Implemented | Deterministic clusters and explainable incident suggestions are available through tested services and REST endpoints; reviewed incident lifecycle remains. |
| Verification view | Partial | Claim/evidence status and exact location APIs exist; a dedicated full-screen verification workspace remains. |

## Search, analysis, and presentation

| Capability | Status | Boundary |
|---|---|---|
| Universal search | Partial | FTS indexes normalised items, including imported documents/media; modality-complete indexing does not. |
| Advanced filters | Partial | Basic text/date/source/language/country filters exist; Boolean, phrase, entity, semantic, location, evidence, modality, and confidence filters do not. |
| Multilingual handling | Planned | Language metadata can be carried; detection, translation, aliases, and translation provenance do not exist. |
| Timelines/time series/change points | Partial | Timeline and deterministic hour/day/week/month time-series summaries exist; spikes, comparisons, snapshots, and change points do not. |
| Source/perspective comparison | Partial | Source comparison summarizes observations, countries, freshness, modality, and evidenced records; framing, omissions, and diversity controls do not. |
| Geospatial primitives | Partial | Country/coverage/geographic-scope fields and directory discovery exist; geocoding, maps, geofences, affected areas, and route observations do not. |
| Cited reports/exports/briefings | Planned | No complete report/export/publishing pipeline. |

## Field, emergency, resilience, OSINT, profiles, and secure submissions

| Capability group | Status | Boundary |
|---|---|---|
| CAP and warning feeds | Partial | CAP parsing and some public connectors exist; broad national/local coverage is incomplete. |
| Hazard/road/service/emergency layers | Planned | No complete layer model/source packs. |
| Route and area awareness | Planned | No route calculation or source-age/confidence route workflow. |
| Community reports and follow-up | Planned | No complete text/voice/media/location report workflow. |
| Offline maps/cache/queued sync/resumable sync | Planned | No offline/resilience data layer. |
| User-controlled alternate transport and outage diagnosis | Planned | No implementation. |
| OSINT discovery | Partial | Catalog, live directories, web search, and Wikidata lookup exist; broad global discovery/ranking is incomplete. |
| Passive infrastructure/public-record research | Planned | No dependable complete modules. |
| Media forensics | Partial | Metadata, linked captions, timestamps, and optional OCR exist; keyframes, similarity, and source history do not. |
| Profile schema and profile packs | Planned | No profile implementation. |
| Collaboration and publishing controls | Partial | Local workspaces exist; roles, permissions, review, version history, audit, and controlled publishing do not. |
| Whistleblowing and secure submissions | Planned | No isolated submission/reviewer/encryption/follow-up service. |

## Interfaces and deployment

| Capability | Status | Boundary |
|---|---|---|
| REST API | Implemented | Workspaces, sources, discovery, ingestion, items, search, analysis, evidence, research, commands, exports, and local file import routes exist. |
| WebSocket/SSE | Planned | No dependable streaming update interface. |
| CLI/Python client | Planned | No supported client. |
| Webhooks/scheduled jobs | Partial | Scheduled source jobs and scheduler loop exist; outbound webhooks/general automation do not. |
| MCP server | Planned | No MCP server. |
| Browser/mobile capture | Planned | No extension, bookmarklet, share target, or screenshot capture. |
| Lightweight local/headless deployment | Implemented | Packaging/configuration supports lightweight local/headless operation; full cross-platform qualification remains. |
| Hardware/network self-assessment | Planned | No adaptive self-assessment policy. |

## Reconciled ingestion evidence

The recently completed ingestion work provides:

- universal HTTP normalisation for JSON envelopes, CSV, XML, CAP, sitemaps,
  plain text, and Markdown;
- a real multipart file-import API with a 25 MiB limit, safe storage, SHA-256,
  raw observation, source, indexed items, and provenance;
- local text, Markdown, HTML, CSV, JSON, PDF, DOCX, ODT, and image OCR paths;
- typed optional-dependency errors instead of fabricated extraction;
- remote/local audio-video metadata inspection without downloading remote media;
- OpenGraph/JSON-LD media metadata, linked captions/transcripts, WebVTT/SRT
  parsing, and timestamp-ready observations;
- local directory helpers and frontend file/source-manifest controls;
- source metadata for family, role, modality, access, licensing, language, and
  geographic coverage.

These are not a claim that every source class is complete. Optional parsers are
not guaranteed in the minimal runtime, and media inspection does not yet provide
local speech-to-text, video keyframes, visual analysis, or complete platform
collectors.

## Clearly scoped remaining work

The next dependency-ordered work is:

1. Persist parser locator metadata as first-class evidence and type source text,
   extraction, inference, model output, and user notes.
2. Implement claims, annotations, claim/evidence links, corroboration,
   contradiction, uncertainty, source history, and verification views.
3. Extend clustering into reviewed events/incidents and expand the graph with
   aliases, disambiguation, translations, corrections, and historical links.
4. Complete modality/evidence search, multilingual handling, timelines,
   time-series analysis, source comparison, and cited evidence-linked answers.
5. Add cautious geospatial extraction/geocoding, maps, geofences, affected
   areas, and source-backed route observations.
6. Add the remaining ingestion classes: spreadsheets, presentations, archives,
   repository events, social/federated sources, webhooks, calendars,
   observability, local speech-to-text, keyframes, and image-region evidence.
7. Implement Follow, Research, Incident, Field, and Idea workflows on shared
   data, then add profiles, offline operation, queued/resumable sync, and field
   layers.
8. Add passive OSINT/public-record modules, reports, collaboration, CLI,
   Python/MCP interfaces, browser/mobile capture, and controlled publishing.
9. Build isolated secure-submission services and complete deployment,
   dependency, cross-platform, and security qualification.

No item in this section is represented as complete. Each must be implemented,
wired, tested, and documented before its status changes.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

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

## Phase 0 reconciliation audit — 2027-01-02

This is the latest authoritative baseline after auditing the complete repository tree through the GitHub API: 84 tracked files, 26 Markdown documents, 20 backend service modules, 46 API routes, 21 database tables/virtual tables, 16 test files, frontend source, packaging, Docker, Compose, and CI.

### Verified implementation inventory

Implemented foundations:

- FastAPI application lifecycle and 46 real routes.
- SQLite persistence with 21 tables/virtual tables.
- Workspace and source CRUD.
- RSS/Atom, GDELT, basic webpages, selected public-data connectors, Google News RSS generation.
- Universal JSON, CSV, XML, CAP, sitemap, text, and Markdown normalization.
- Local file import, raw observations, hashes, provenance, retries, locks, scheduler, health history, and ingestion runs.
- Basic PDF, DOCX, ODT, HTML, JSON, CSV, Markdown, and text extraction.
- Media metadata and linked caption/transcript observations.
- Optional Tesseract OCR foundation.
- Deterministic matching, clustering, entities, aliases, relationships, timelines, and incident suggestions.
- Evidence fragments, evidence locations, claims, claim/evidence links, annotations, support/contradiction/neutral stances.
- FTS search, deterministic research packets, deterministic commands, browser speech input, OPML, export, Docker/Debian foundations.
- Approximately 80 backend test functions.

These are foundations, not proof that the full platform requirements are complete.

### Confirmed reconciliation defects

P0-001 — Source-kind contract mismatch. The source catalog contains atom entries, while schemas do not accept atom consistently. Public-data metadata advertises weather and FIRMS, but the connector dispatcher and source schemas do not make those paths executable.

P0-002 — ReliefWeb is advertised but the dispatcher supplies no required app name, so the normal path fails deterministically.

P0-003 — Unexpected ingestion exceptions can leave the collection lock and ingestion run unfinished because cleanup is not exception-safe.

P0-004 — Invalid parser-location metadata is silently discarded instead of being recorded as a visible provenance failure.

P0-005 — Duplicate content uses a workspace/content-hash uniqueness constraint and INSERT OR IGNORE, which can discard the second source’s normalized relationship and provenance even though raw observations remain.

P0-006 — Ingestion state is committed through fragmented database calls without a transaction covering the logical source/run lifecycle.

P0-007 — User-supplied outbound URLs lack one centralized SSRF/private-network/DNS-rebinding policy. This is not acceptable for remote deployment.

P0-008 — Schema evolution uses CREATE TABLE IF NOT EXISTS and column checks without versioned migrations, history, backfill, downgrade handling, or migration tests.

P0-009 — Search catches broad SQLite operational errors and silently falls back to LIKE, hiding infrastructure and FTS integrity failures.

P0-010 — A single evidence fragment is limited to one evidence location, despite the broader locator requirements.

P0-011 — Source metadata copied to items at ingestion is not reconciled when source metadata changes.

P0-012 — Test isolation is defective: test_app.py creates one module-level temporary database and does not reliably reset/remove it between tests.

P0-013 — There are no browser, frontend, Docker runtime, installed-package, migration, security, accessibility, offline, or end-to-end qualification suites.

P0-014 — Frontend labels offline mode as cached/queued operation, but there is no offline data store, API cache, sync queue, conflict resolution, or queued mutation implementation.

P0-015 — Browser voice commands execute final speech automatically without confirmation, command preview, stale-session protection, cancellation, or voice audit.

P0-016 — Frontend labels data live although the implementation is polling/manual-refresh based and has no SSE/WebSocket update path.

P0-017 — Frontend silently tolerates failures for clusters, entities, and graph data, allowing partially broken workspace views without clear subsystem failure reporting.

P0-018 — CSV source-manifest import uses naive comma splitting and can corrupt quoted, escaped, embedded-comma, or multiline fields.

P0-019 — Source-manifest import uses concurrent independent POSTs without transaction, rollback, or detailed per-source result handling.

P0-020 — PWA configuration lacks the runtime API caching, icons, and offline behavior required by its labels.

P0-021 — Debian package architecture is declared all while potentially bundling architecture-specific native dependencies.

P0-022 — Debian packaging is not reproducible, has unsafe PID-file handling, does not robustly handle stale/reused PIDs, and suppresses desktop-database dependency failures.

P0-023 — Docker and Debian install different optional document dependencies and therefore advertise different capabilities.

P0-024 — Docker runs as root, uses floating base tags, has no healthcheck, no backup/restore procedure, no migration command, and Compose publishes port 8000 on all host interfaces.

P0-025 — CI lacks frontend/browser/security/dependency/licence/container/Docker/install/migration/backup/restore/accessibility/offline/API-contract gates, uses broad write permission, creates releases on every push, and repeats hardcoded version values.

P0-026 — pyproject.toml does not declare optional document/media/OCR dependencies, development tooling, coverage, linting, typing, scanning, or reproducible Python dependency locking.

### Phase 0 closure requirement

Phase 0 remains active. No later phase may begin until:

- every P0 defect is either fixed and verified, or explicitly rejected/deferred by a recorded decision;
- all baseline tests are isolated and deterministic;
- the complete relevant test/build/qualification commands have run successfully;
- implementation status in this roadmap and PLATFORM_IMPLEMENTATION_LEDGER.md matches the live code;
- README and supporting documents no longer make claims beyond verified behavior;
- the Phase 0 gate record contains commit, test, build, packaging, deployment, and security evidence.

No Phase 1 work has started.

## Sequence status

Any phases, batches, implementation orders, or rollout sequences written in this supporting document are historical or subject-specific source material. The only active implementation sequence is in [ROADMAP.md](ROADMAP.md).

## Status corrections from complete Phase 0 audit — 2027-01-02

The following distinctions are authoritative:

- Core claim persistence, evidence links, and explicit support/contradict/neutral stances: Implemented foundation.
- Automatic source-independent corroboration and contradiction analysis: Planned.
- Verification state transitions, review history, withdrawals, retractions, and dedicated review UI: Planned/Partial, not Implemented.
- Deterministic item clustering and incident suggestions: Implemented foundation.
- Durable events, incident lifecycle, event versions, affected-area state, and replay: Planned.
- Source catalog metadata: Implemented.
- A connector: Implemented only when catalog entry, schema, dispatcher, configuration, tests, and documentation all agree. Weather, FIRMS, ReliefWeb, and atom currently require reconciliation as recorded in ROADMAP.md.
- PWA static-shell support: Partial. Offline data storage, mutation queue, conflict resolution, and synchronization: Planned.
- CI/build/package smoke workflow: Partial release qualification, not full production CI.

The complete current defect list is in the Phase 0 audit section of ROADMAP.md. Do not mark any item Implemented until the execution-lock definition and phase gate evidence are satisfied.

## Phase 0 qualification evidence — 2027-01-02

GitHub Actions workflow run 128 completed successfully for commit ccce2187411f9ac42471d708d3dd394a35fc85b0: frontend production build, backend pytest invocation, API health smoke test, Debian build, package validation, and extracted-package smoke checks passed according to the existing workflow.

This does not close G0. The workflow does not yet cover browser behavior, frontend tests, Docker runtime, actual Debian installation/launcher behavior, migrations, security, accessibility, offline synchronization, or the complete failure-state contract. Those gaps remain active Phase 0 work.

## Phase 0 remediation progress — live main

The following Phase 0 work has now been implemented on main and is awaiting the final qualification run for the latest commits:

- P0-003: ingestion lock release and unfinished-run cleanup now execute through an exception-safe wrapper.
- P0-004: invalid parser evidence locations now raise visible errors instead of being silently discarded.
- P0-005: duplicate normalized content now retains a provenance record for each independent raw source observation.
- P0-007: a centralized outbound URL policy now rejects non-HTTP targets, embedded credentials, localhost, local hostnames, and special/private IP literals for discovery and source connectors. DNS-rebinding protection and workspace allowlists remain open hardening work.
- P0-001/P0-002: atom and weather source contracts were aligned; configured ReliefWeb appname and weather query parameters are now dispatched. FIRMS remains explicitly credential/configuration-bound and is not accepted as a normal source kind yet.
- P0-006/P0-012/P0-013: isolated test fixtures, direct route qualification, coverage reporting, package smoke qualification, Docker build/health qualification, and frontend qualification were added by the Phase 0 test/deployment batch.
- P0-008/P0-023/P0-024/P0-025/P0-026: Docker, Debian, dependency, package architecture, version discovery, non-root/healthcheck, and CI qualification were aligned. The successful qualification run 164 is recorded in the ledger.

Still open before G0:

- complete verification of the latest commits through the qualification workflow;
- transaction boundaries for the full ingestion lifecycle;
- source-family and duplicate-item model decisions beyond provenance preservation;
- schema migration framework and upgrade tests;
- evidence-location multiplicity and full locator history;
- source metadata reconciliation for already-ingested items;
- full browser, security, accessibility, offline, and API-contract qualification;
- final archive/hash refresh after all documentation changes;
- explicit resolution of any remaining connector and deployment findings.

Phase 1 remains blocked.