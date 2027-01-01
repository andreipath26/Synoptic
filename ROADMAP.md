# Synoptic Master Roadmap

Status: AUTHORITATIVE
Last reconciled: 2027-01-02
Repository: andreipath26/Synoptic

This is the single authoritative implementation roadmap for Synoptic. It controls implementation order, dependencies, phase status, completion gates, scope decisions, and current next work. All other planning, research, specification, design, and status files are supporting documents.

## 1. Authority and operating rules

### Precedence

1. ROADMAP.md controls implementation order, dependencies, phase status, and completion gates.
2. PLATFORM_IMPLEMENTATION_LEDGER.md records evidence-backed status but does not choose the next phase.
3. Narrowly scoped specifications control technical detail within their domain.
4. Research documents provide rationale and options, not commitments.
5. README.md is the public product overview.
6. Brainstorming and superseded plans do not override this file.

Every conflict must be recorded in the decision log. It must not be silently resolved by copying text from one document to another.

### Status vocabulary

- Implemented — real end-to-end path for the stated scope; success and failure paths tested; production build works; documentation, security, and licensing match.
- Partial — a real usable foundation exists, but the documented capability is incomplete.
- Planned — accepted requirement without a dependable implementation.
- Blocked — cannot proceed until a recorded dependency or decision is resolved.
- Deferred — intentionally scheduled after higher-priority work.
- Rejected — outside product scope.
- Superseded — replaced by a newer decision.

A schema table, UI label, route stub, isolated test, research note, or mock is not an implemented feature.

### No-forward rule

A phase cannot be marked complete while gate-critical requirements remain open. Every batch must read the current docs and code, make an end-to-end change, update evidence, run relevant tests/builds, and update this roadmap plus the implementation ledger.

### Source-collection invariant

Enabled sources are independent inputs. Synoptic collects all enabled sources in the same run, preserves each source's provenance and health, and records failures individually. One source never silently substitutes for another.

### Product invariant

Synoptic is local-first and free-first. Core monitoring, evidence, search, analysis, commands, and useful research remain usable with paid providers and inference disabled.

## 2. Product definition and boundaries

Synoptic is a user-configurable platform for monitoring, deterministic aggregation, evidence-preserving research, incident analysis, field and humanitarian information, OSINT and public-record investigation, geospatial analysis, idea tracking, forecasting, optional constrained model assistance, reports, alerts, exports, API, MCP, CLI, and voice control.

It is not a fixed editorial news dashboard, a replacement for sources, an autonomous decision-maker, a safety guarantee, a tactical targeting system, a weapons or intrusion tool, covert surveillance, a bypass for authentication/paywalls/DRM/access controls, or a system that presents model-generated claims as facts.

### Canonical workflow modes

1. Follow — monitor subjects, sources, entities, locations, and rules.
2. Research — investigate questions, collect evidence, compare sources, track claims, and produce cited work.
3. Incident — track an event through chronology, contradictions, affected areas, and status changes.
4. Field — operate with low bandwidth, intermittent connectivity, offline packs, check-ins, and synchronization.
5. Idea — track concepts, assumptions, arguments, evidence, and evolution.
6. Forecast — make versioned probabilistic judgments with explicit horizons, evidence, uncertainty, resolution, and calibration.

Dashboard views are separate from operating modes: Command Center, Research Desk, and Modular World View.

## 3. Shared invariants

1. Raw observations are preserved and never overwritten by derived results.
2. Derived records retain source lineage and transformation provenance.
3. Publication time and collection time remain separate.
4. Original text is preserved when permitted; translations never replace it.
5. Media references retain timestamps or region locators where possible.
6. Articles, media mentions, claims, and events are separate objects.
7. Syndicated copies and translations do not count as independent corroboration.
8. Verification can be upgraded, downgraded, disputed, withdrawn, and retracted.
9. Forecasts are separate from observations and claims.
10. Deterministic and model-derived results are visibly distinct.
11. Inference is optional and cannot be required for core operation.
12. Private data is private by default.
13. External side effects require authorization and confirmation.
14. Every visible feature has honest empty, loading, stale, partial, failed, unavailable, and success states.
15. Source failures are preserved and visible.
16. Licensing, terms, rate limits, retention, and deletion rules are explicit.
17. A coordinate is not event verification, a route is not a safety conclusion, and a model score is not a fact.

## 4. Verified live baseline

### Implemented foundation

- FastAPI backend, SQLite persistence, workspace CRUD, source CRUD and health.
- RSS/Atom, basic webpages, GDELT, selected public-data connectors, Google News through RSS.
- Universal HTTP ingestion for several JSON, CSV, XML, CAP, sitemap, text, and Markdown paths.
- Local file import, hashes, raw observations, provenance, basic PDF/DOCX/ODT/HTML/JSON/CSV/Markdown/text extraction.
- Conservative media metadata, linked captions/transcripts, optional Tesseract OCR foundation.
- Concurrent independent collection, retries, conditional requests, locks, scheduler loop, ingestion history, per-source failures.
- Deterministic matching and clustering; conservative entities, aliases, normalized relationships, graph, timeline rows, incident suggestions.
- Evidence fragments and evidence-location records; claims, claim/evidence links, annotations, support and contradiction stances.
- SQLite FTS search with basic filters; deterministic research packets; deterministic command parsing; browser speech input.
- Preact/Vite dashboard foundation; Docker, Compose, Debian packaging; meaningful Python tests.

### Partial foundation

- Webpage change monitoring, source governance, document breadth, media processing, OCR evidence, universal search, multilingual handling.
- Entity resolution, source-family independence, durable events, verification state machine, research projects, reports, voice sessions, PWA/offline presentation.
- API/service decomposition, deployment hardening, reproducible dependencies, security controls, frontend/build/e2e testing, collaboration.

### Planned or absent

- First-class Follow, Incident, Field, Idea, and Forecast models.
- Alerts, notification delivery, first-class locations/geometries/routes/geofences, historical replay.
- Full source-family lineage, MCP, CLI, SSE/WebSocket events, authentication, permissions, audit events.
- Offline synchronization, secure whistleblower boundary, report authoring, plugin isolation, PostgreSQL/worker-scale deployment.
- Production CI, release qualification, bounded model adapter, forecast revisions, resolution, scoring, and calibration.

The current platform is a local/single-user foundation, not a hardened multi-user deployment.

## 5. Target architecture

source registry → connectors and collectors → raw observations → normalization and indexing → evidence/provenance → entities, locations, events, and relationships → verification/reconciliation → workflow engine → alerts, maps, reports, API, MCP, CLI, voice → optional model layer

Connectors collect and report; normalization preserves raw input; evidence precedes interpretation; workflow modes call shared services; all surfaces call canonical tools; models receive bounded evidence packets and cannot bypass authorization.

## 6. Authoritative phase order

### Phase 0 — Reconciliation, governance, and baseline lock

Status: Planned; current next phase. Priority: P0. Gate: G0.

Deliver: classify every document; establish authority notices; reconcile code against the ledger; define canonical vocabulary; identify stale implemented claims; record tests/build/deployment commands; create dependency, migration, licensing, privacy, and security inventories.

Acceptance: every substantive document links here; every capability has an honest status and roadmap ID; contradictions are recorded; baseline tests/builds are recorded; no undocumented scope is committed.

### Phase 1 — Evidence, provenance, and storage spine

Status: Partial foundation; gate open. Priority: P0. Gate: G1.

Complete source manifests, connector versions, collection runs, immutable raw observations, versions, hashes, source lineage, evidence fragments, exact locators, transformations, audit events, retention, and deletion metadata. Extend provenance to clusters, entities, events, reports, alerts, forecasts, translations, geocoding, routes, user edits, and model outputs.

Acceptance: every derived result traces to raw input; historical versions are retrievable; text/document/media/API locators work; retention/deletion are auditable; malformed, stale, missing, superseded, and withdrawn evidence are tested.

### Phase 2 — Schema migrations and service boundaries

Status: Planned. Priority: P0. Dependencies: G0, G1. Gate: G2.

Add versioned migrations, upgrade/downgrade tests, service separation from the large route module, API versioning, canonical errors, shared services for API/UI/jobs/commands/MCP/voice, idempotency, cancellation, and durable job state.

Acceptance: clean databases build from migrations; existing databases upgrade safely; no surface duplicates business logic; jobs resume/cancel/inspect correctly.

### Phase 3 — Source registry and resilient ingestion

Status: Partial foundation; gate open. Priority: P0. Dependencies: G1, G2. Gate: G3.

Use one versioned contract: discover, validate, collect, normalize, record raw, emit observations, report health, apply retention/deletion. Complete free-first families: RSS/web/API, JSON/XML/CAP/CSV/spreadsheets/sitemaps, documents/archives, audio/video/transcripts/live windows, images/OCR, datasets, repositories, newsletters/email/bookmarks, permitted social/federated sources, webhooks/calendars/tasks/observability, browser/mobile capture.

Every source declares modality, language, geography, publisher/family, access, licensing, retention, deletion, credentials, rate limits, freshness, failure policy, kill switch, and provenance guarantees.

Acceptance: enabled sources collect independently; failures persist individually; retries/backoff/health/freshness/history work; arbitrary URL and credential access are prohibited; paid sources can be disabled; advertised connectors are wired end to end.

### Phase 4 — Normalization, multilingual handling, indexing, and search

Status: Partial foundation. Priority: P0. Dependencies: G1, G3. Gate: G4.

Deliver canonical items, language/script detection, original/translation relationships, translation provenance, hardened incremental FTS, Boolean/phrase/source/date/language/country/entity/location/modality/evidence/confidence filters, source-family-aware ranking, saved searches, and coverage-gap visibility.

Acceptance: search works without inference; every result links to evidence; translations and syndication do not inflate source counts; ranking inputs and missing coverage are inspectable.

### Phase 5 — Entities, locations, events, claims, and verification

Status: Partial foundation; major gate open. Priority: P0. Dependencies: G1, G3, G4. Gate: G5.

Add first-class entities, aliases, publishers, source families, locations, location mentions, events, event versions, claims, hypotheses, relationships, timelines, support/contradiction, and verification transitions. Verification states include unverified, single-source, pending, corroborated, confirmed, disputed, withdrawn, and retracted. Each transition records evidence, source independence, rule version, timestamp, origin, and explanation.

Acceptance: events are separate from articles; source independence uses lineage; claims retain support/contradiction/neutral evidence; verification upgrades and downgrades; event history replays; corrections and withdrawals propagate; no model is required.

### Phase 6 — Workflow engine

Status: Partial Research foundation; other modes planned. Priority: P0. Dependencies: G5. Gate: G6.

Implement Follow definitions, Research projects and reports, Incident lifecycle and chronology, Field assignments and reports, Idea concepts and arguments, and Forecast questions/horizons/outcomes/revisions/resolution. All modes share identifiers, evidence, provenance, authorization, and state transitions.

Acceptance: all six modes have backend workflows and real APIs; transitions preserve state; every mode has honest failure states; no mode is only a dashboard label.

### Phase 7 — Geospatial and temporal intelligence

Status: Metadata-only foundation. Priority: P0. Dependencies: G5, G6. Gate: G7.

Deliver place extraction, geocoding, ambiguity resolution, coordinate confidence, location roles, boundaries, point-in-polygon, GeoJSON, affected areas, buffers, geofences, OSRM/Valhalla adapters, reachability, route uncertainty, service/resource layers, timeline replay, and offline route/map packs.

Acceptance: every spatial result includes confidence/freshness/coverage/provenance; geometry edge cases are tested; routes replay from stored inputs; uncertain coordinates cannot appear as confirmed event locations; geospatial analysis works without inference.

### Phase 8 — Monitoring, alerts, and automation

Status: Scheduler foundation only; alert subsystem absent. Priority: P0. Dependencies: G5, G6, G7. Gate: G8.

Implement polling/stream windows, event bus, SSE/WebSocket, deterministic alert rules, geofence/route alerts, corroboration thresholds, escalation and source-failure alerts, cooldown/deduplication, acknowledgement, delivery history, Web Push, ntfy, webhooks, and scheduled reports.

Alert lifecycle: candidate, active, updated, stale, resolved, expired, withdrawn.

Acceptance: each alert exposes rule and evidence; alerts are reproducible; duplicate/cooldown behavior is tested; delivery failures persist; source failure is visible; external actions require authorization.

### Phase 9 — Field, humanitarian, resilience, and low-bandwidth operation

Status: Planned. Priority: P1. Dependencies: G6, G7, G8. Gate: G9.

Implement offline frontend, local queue, safe synchronization, conflict resolution, resumable sync, offline evidence packs, local maps, check-ins, community reports, humanitarian services, movement/route awareness, communications awareness, alternate lawful transport profiles, low-bandwidth mode, and accessibility/language support.

Acceptance: field workflows complete without continuous connectivity; queued records synchronize without loss or silent overwrite; conflicts are visible; private data is protected; live-source loss is honest. Access-resilience features never bypass authentication, DRM, paywalls, access controls, or source restrictions.

### Phase 10 — Secure submissions and sensitive workflows

Status: Planned. Priority: P0 before public deployment. Dependencies: G1, G2, G9. Gate: G10.

Implement anonymous/confidential/identified submissions, encryption, minimal metadata, isolated reviewers, secure follow-up, encrypted file handling, retention/deletion, integrity, publication controls, separate deployment, and AI-disabled-by-default processing.

Acceptance: threat model, metadata minimization, reviewer isolation, deletion, retention, encrypted backup/restore, and submission isolation are tested. This is not a normal connector.

### Phase 11 — Canonical API, CLI, MCP, and voice

Status: REST and basic browser voice foundation; gate open. Priority: P1. Dependencies: G2, G6, G8. Gate: G11.

Build versioned REST/OpenAPI, CLI, typed tools, MCP, optional SDK, scheduled jobs, frontend, and voice over one service layer. Tools enforce query/action distinction, typed arguments, stable errors, authorization, audit, cancellation, idempotency, workspace scoping, rate limits, and bounded network/filesystem access.

Voice pipeline: speech → transcript → deterministic parser → validated command → confirmation if required → canonical tool/workflow → visual and optional spoken result.

Acceptance: typed, voice, CLI, API, and MCP operations are equivalent; read-only voice works without an LLM; destructive/external commands require confirmation; stale sessions cannot mutate current state; all calls are auditable.

### Phase 12 — Forecasting and calibration

Status: Absent from implementation. Priority: P1. Dependencies: G1, G4, G5, G6, G7, G8. Gate: G12.

Forecasts contain precise question, scope, outcome, horizon, baseline, evidence snapshot, assumptions, counterevidence, method, probability, uncertainty, publication time, resolution criteria, outcome, and calibration history. Deterministic indicators include frequency, recurrence, velocity, escalation, spread, seasonality, change points, persistence, source independence, corroboration, hazards, leading indicators, and missing-data penalties.

Forecasts are versioned and scored with Brier score, reliability diagrams, and calibration by domain, geography, horizon, methodology, and source regime.

Acceptance: forecasts are separate from facts; every probability has evidence/method/uncertainty; history is never overwritten; resolution is explicit; backtesting and model-disabled forecasting work; no certainty or safety guarantee is claimed.

### Phase 13 — Optional constrained model layer

Status: Planned and deferred until deterministic foundations are usable. Priority: P2. Gate: G13.

Allowed uses are bounded classification, translation, query normalization, summarization, cluster proposals, contradiction explanation, and optional forecast proposals. Models receive bounded evidence packets and return evidence IDs, counterevidence, uncertainty, inference status, unanswered questions, method/provider, and model version.

Acceptance: disabling inference leaves the platform functional; outputs are provenance-linked and schema-validated; authorization cannot be bypassed; injection tests pass; deterministic and model-derived results are distinct.

### Phase 14 — Profiles, plugins, collaboration, and interoperability

Status: Planned; collaboration partial. Priority: P1. Dependencies: G2, G6, G10, G11. Gate: G14.

Implement personal/community, journalism/research, humanitarian/emergency, public safety, security/risk, business/infrastructure, and specialist profiles. Add controlled plugins with trust/signing, isolation, allowlists, permissions, limits, revocation, licensing, and retention. Add users, roles, permissions, reviews, history, publishing, audit, and adapters for GeoJSON, CAP, OPML, STIX/TAXII, MISP, and OpenCTI.

Acceptance: profiles change real behavior; plugins cannot access arbitrary shell/SQL/filesystem/credentials/network; imports/exports preserve provenance; permissions are enforced in services; publishing is explicit and reviewable.

### Phase 15 — Hardening, deployment, and release

Status: Basic Docker/Debian only. Priority: P0 before remote/public release. Gate: G15.

Complete authentication, workspace isolation, secret management, encryption, backup/restore, migrations, observability, audit, abuse prevention, accessibility, internationalization, pinned dependencies, deployment profiles, PostgreSQL/workers where needed, dependency/secret/licence/container scanning, frontend/API/browser/migration/Docker/offline/security tests, signed artifacts, production smoke tests, and disaster recovery.

Final gate requires all required prior gates closed, full tests and frontend build passing, clean installation, safe migrations, verified restore, free-first mode, model-disabled mode, honest source failures, security tests, and documentation pointing to this roadmap.

## 7. Mandatory dependency rules

1. Provenance precedes interpretation.
2. Storage precedes interfaces.
3. Source contracts precede source expansion.
4. Deterministic paths precede model paths.
5. Evidence precedes forecasting.
6. Authorization is enforced at execution.
7. Security boundaries precede sensitive features.
8. One capability has one canonical owner.
9. Open gate-critical defects stop phase completion.
10. Every phase leaves a usable system.

## 8. Required work-item format

Each item must state: roadmap ID, status, priority, dependencies, owner, scope, out-of-scope behavior, implementation evidence, tests/build/security/licensing evidence, acceptance criteria, and gate. Narrative descriptions never replace evidence.

## 9. Supporting-document map

| File | Role |
| --- | --- |
| PLATFORM_IMPLEMENTATION_LEDGER.md | Evidence-backed current status |
| PLATFORM_COMPLETION_SPEC.md | Detailed acceptance requirements |
| PLATFORM_INTEGRATION_RESEARCH.md | Research and architectural rationale |
| GODS_EYE_VIEW_INTEGRATION_ROADMAP.md | Supporting spatial/operational/forecasting reference |
| PROFILE_ROADMAP.md | Profile-specific requirements |
| SOURCE_MODEL.md | Source and observation model |
| SOURCE_DIRECTORY.md | Source discovery reference |
| OSINT_CAPABILITIES.md | OSINT capability and safety detail |
| FIELD_AND_EMERGENCY_MODE.md | Field-mode requirements |
| HUMANITARIAN_MOVEMENT_SAFETY.md | Humanitarian movement requirements |
| WHISTLEBLOWING.md | Secure submission requirements |
| ACCESS_RESILIENCE.md | Lawful access-resilience requirements |
| LIVE_STREAMING.md | Streaming requirements |
| FRESHRSS_ASSESSMENT.md | Ingestion research |
| CAPABILITIES_AND_PRODUCT_PILLARS.md | Capability taxonomy |
| CONFLICT_SITUATIONAL_AWARENESS.md | Conflict profile requirements |
| DISCOVERY_AND_FIRST_RUN.md | Discovery/onboarding requirements |
| DASHBOARD_MODES.md | Dashboard behavior |
| RESEARCH_AND_TRACKING.md | Research/tracking detail |
| NON_CENSORSHIP_AND_USER_CONTROL.md | Product policy |
| BRAINSTORMING.md | Product background and exploration |
| README.md | Public overview |
| docs/design/SYNOPTIC_UI_REFERENCE.md | Visual reference |
| AGENTS.md | Repository operating instructions |

Every supporting file must link to the authoritative implementation roadmap. If a supporting file conflicts with this roadmap on order or status, this roadmap wins; the supporting file remains authoritative only for detailed requirements in its narrow domain.

## 10. Decision log

### D-001 — One authoritative roadmap

Date: 2027-01-02. Decision: ROADMAP.md is the sole implementation authority. Reason: overlapping roadmaps, specifications, research, and status claims. Migration: add authority notices and links; retain subject-matter documents as support.

### D-002 — Foundation, not complete platform

Date: 2027-01-02. Decision: ingestion, evidence, claims, search, clustering, entities, research packets, commands, voice input, dashboard, and packaging are real foundations; incidents, alerts, geospatial intelligence, forecasting, MCP, offline sync, secure submissions, authentication, and collaboration remain incomplete.

### D-003 — Forecasting is first-class but dependency-bound

Forecasting is a first-class capability, but it depends on evidence, event, verification, temporal, alert, and outcome foundations. It is not currently implemented.

### D-004 — Voice is deterministic

Voice is an interface over the canonical command/tool layer. It does not create an alternate authorization or business-logic path.

## 11. Current next work

The next implementation batch is Phase 0. Creating this file does not itself close G0. Remaining Phase 0 work is:

1. Add the standard authority notice to every supporting planning/specification/research/status document.
2. Link README prominently to ROADMAP.md.
3. Reconcile the implementation ledger against this roadmap.
4. Create the initial roadmap item inventory with IDs and current evidence.
5. Record actual test/build results.
6. Resolve contradictory implemented language.
7. Close G0 before advancing to Phase 1.

No later phase should be reported complete until its gate is closed here and supported by repository evidence.