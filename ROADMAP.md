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

# 12. Complete consolidated repository document archive

# Synoptic Master Roadmap

**AUTHORITATIVE CONSOLIDATED EDITION**

Last reconciled: 2027-01-02
Repository: andreipath26/Synoptic

This file is the single source of truth for Synoptic. It contains both the dependency-ordered implementation roadmap and the complete consolidated contents of the repository's substantive planning, specification, research, status, policy, deployment, and design documents.

Nothing in the supporting files is intended to be the only place where a requirement exists. The supporting files remain as convenient source copies and narrower references, but the complete source material is reproduced below.

## How to use this file

- Sections 1–11 are the canonical execution plan, status model, dependencies, and gates.
- Section 12 contains the complete repository document archive used to build this roadmap.
- When changing scope, requirements, order, status, or acceptance criteria, update this file first.
- Supporting documents may be updated afterward for convenience, but they must not contain requirements absent from this file.
- A capability is not Implemented merely because it appears in the archive or in a supporting document.

## Consolidation rule

Where the archived documents repeat or contradict one another, the canonical sections above control. The archive is preserved for completeness and traceability; it is not a second authority.

## Repository inventory

The implementation, tests, packaging, and deployment files audited for this consolidation are:

- .github/workflows/build-deb.yml
- .gitignore
- Dockerfile
- docker-compose.yml
- packaging/deb/build-deb.sh
- packaging/deb/synoptic
- packaging/deb/synoptic.desktop
- packaging/deb/synoptic.svg
- pyproject.toml
- app/db.py
- app/main.py
- app/schemas.py
- app/services/claims.py
- app/services/clustering.py
- app/services/commands.py
- app/services/commoncrawl.py
- app/services/connectors.py
- app/services/discovery.py
- app/services/documents.py
- app/services/entities.py
- app/services/local_files.py
- app/services/matching.py
- app/services/media.py
- app/services/public_data.py
- app/services/reliability.py
- app/services/rss.py
- app/services/scheduler_core.py
- app/services/searxng.py
- app/services/source_catalog.py
- app/services/source_directory.py
- app/services/universal.py
- app/services/web.py
- app/services/wikidata.py
- frontend/index.html
- frontend/package.json
- frontend/package-lock.json
- frontend/src/main.jsx
- frontend/src/styles.css
- frontend/vite.config.js
- tests/test_app.py
- tests/test_claims.py
- tests/test_clustering.py
- tests/test_commoncrawl.py
- tests/test_discovery.py
- tests/test_documents.py
- tests/test_entities.py
- tests/test_incident_suggestions.py
- tests/test_knowledge_graph.py
- tests/test_local_files.py
- tests/test_media.py
- tests/test_public_data.py
- tests/test_scheduler_core.py
- tests/test_searxng.py
- tests/test_universal.py
- tests/test_wikidata.py

---

## Consolidated source document 1: ACCESS_RESILIENCE.md

Original path: ACCESS_RESILIENCE.md

BEGIN COMPLETE SOURCE COPY

# Access Resilience and Censorship Resistance

Synoptic should remain useful when a user's network, region, ISP, institution, or government blocks or filters information.

This is an access-resilience requirement, not a single-provider feature.

## Objective

When a source is inaccessible from the user's current network, Synoptic should:

- detect that access is restricted;
- explain what failed;
- try an available authorised alternative route;
- use alternate official sources or mirrors;
- preserve previously collected evidence;
- keep collecting through a user-controlled remote collector where configured;
- avoid exposing the user's research interests unnecessarily.

Synoptic should never pretend that a source was successfully checked when it was not.

## User-controlled access routes

A user may configure one or more egress routes:

- direct connection;
- HTTP proxy;
- HTTPS proxy;
- SOCKS5 proxy;
- user-owned VPN;
- user-owned remote collector;
- Tor routing where appropriate;
- a self-hosted relay;
- a trusted server in another region;
- an organisation's approved gateway;
- local network access;
- delayed synchronisation from another device.

The user must explicitly enable these routes. Synoptic should not silently route data through an unknown third party.

## Remote collectors

A remote collector is a Synoptic worker deployed by the user on another network or server.

It can:

1. fetch an authorised source;
2. normalise the result;
3. encrypt the observation;
4. send only the required data to the user's Synoptic instance;
5. optionally discard the raw response after processing.

The collector should not need access to the user's complete workspace. It should receive only the source jobs assigned to it.

Possible deployments:

- a second home connection;
- a trusted friend's server;
- a VPS;
- a work or research institution's approved server;
- a self-hosted machine in another country;
- a mobile device acting as a temporary collector.

## Alternate-source resolution

When a source is blocked, Synoptic can look for:

- the same publisher's alternate domain;
- an official regional domain;
- an official RSS or Atom endpoint;
- a public API;
- a publisher's podcast or video feed;
- a public mirror operated by the same organisation;
- an official social or federated account;
- a public archive where use is permitted;
- a different primary source reporting the same event;
- a user-provided copy or local file.

Alternate sources must be labelled clearly. Synoptic must never silently present a different source as if it were the original.

## Censorship detection

The source-health system should distinguish ordinary failure from likely network restriction.

Useful signals include:

- DNS resolution failure;
- connection timeout;
- connection reset;
- HTTP block page;
- TLS interception or certificate mismatch;
- region-specific response;
- different results from configured collectors;
- robots or permission denial;
- authentication failure;
- provider outage;
- rate limiting;
- malformed source.

The UI should show:

- direct route status;
- alternative route status;
- last successful observation;
- failure reason;
- timestamp;
- collector used;
- whether the content may be stale.

Detection must be conservative. A failed request is not automatically proof of censorship.

## Privacy

Access resilience can expose sensitive information if implemented badly.

Requirements:

- do not log full URLs by default;
- do not log user queries in relay infrastructure;
- minimise collector metadata;
- encrypt collector-to-server communication;
- rotate collector credentials;
- support one-time or scoped collector tokens;
- isolate users and workspaces;
- keep API keys in the user's secret store;
- make telemetry opt-in;
- show which route was used;
- allow the user to delete route history;
- avoid centralised lists of what every user is researching.

## Local-first fallback

When no route is available, Synoptic should continue to provide:

- previously collected items;
- local files;
- cached metadata;
- saved evidence;
- downloaded material the user is authorised to retain;
- local search;
- local timelines;
- notes and annotations;
- exports;
- manually imported sources.

The system should make staleness visible instead of hiding it.

## Live media resilience

For live sources, Synoptic can support:

- alternative official player URLs;
- official regional endpoints;
- audio-only alternatives;
- radio alternatives;
- captions or transcript feeds;
- official social live feeds;
- user-configured remote collectors;
- fallback broadcasters;
- schedule and status information.

Synoptic should not bypass DRM, pirate streams, remove paywalls, defeat authentication, or redistribute a broadcaster's stream without permission.

## Content integrity

A remote route or alternate source must not weaken evidence integrity.

Each observation should record:

- source URL;
- collector identity;
- route type;
- collection timestamp;
- response timestamp;
- content hash;
- parser version;
- whether the content was complete or partial;
- whether it came from an alternate source;
- whether it was verified against another observation.

If two routes return different content, Synoptic should preserve both observations and flag the difference.

## Operational modes

### Direct mode

Use the user's normal network. This is the default.

### Privacy route mode

Use a user-configured proxy or privacy network for selected sources.

### Remote collector mode

Assign blocked or region-sensitive sources to a user-owned collector.

### Resilient mode

Try the configured route set in priority order, record failures, and use approved alternatives.

### Offline mode

Use local evidence, cached items, and delayed synchronisation.

The user should be able to choose the mode globally or per source.

## User experience

When a source is blocked, show a useful message:

- Source unavailable through the direct route.
- Last successful collection: time.
- Alternative route available: yes/no.
- Alternate source available: yes/no.
- Content currently displayed: current/stale/partial.
- Action: retry, use collector, add proxy, open official page, or add alternative source.

Do not turn access failures into unexplained blank panels.

## Legal and safety boundary

Synoptic may help users reach information through user-controlled, authorised, and lawful routes.

It must not:

- break DRM;
- defeat authentication;
- steal or reuse credentials;
- bypass paid access without permission;
- pirate broadcasts;
- exploit network infrastructure;
- conceal unauthorised activity;
- launch uncontrolled proxies;
- perform covert mass scraping;
- redistribute content against its licence.

The platform should provide transparency, user control, and source attribution while reducing unnecessary dependence on a single network route.

## Acceptance criteria

Access resilience is successful when:

1. a blocked source is detected and clearly labelled;
2. the user can configure an authorised alternative route;
3. a remote collector can fetch selected sources;
4. the user's complete workspace is not exposed to the collector;
5. alternate sources are clearly distinguished;
6. cached evidence remains searchable offline;
7. route and source health are visible;
8. the system never claims to have current data when it only has stale data;
9. content integrity is preserved across routes;
10. no DRM, authentication, paywall, or unauthorised broadcast bypass is required.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 2: AGENTS.md

Original path: AGENTS.md

BEGIN COMPLETE SOURCE COPY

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

END COMPLETE SOURCE COPY

---

## Consolidated source document 3: BRAINSTORMING.md

Original path: BRAINSTORMING.md

BEGIN COMPLETE SOURCE COPY

# Synoptic — Product Brainstorming and Master Concept

> **Tagline:** See what matters.

## 1. Product decision

**Synoptic** is a user-configurable intelligence and monitoring platform.

It is not a conflict dashboard, war dashboard, geopolitical dashboard, or fixed news product. The user decides what Synoptic watches. A user can create a workspace for any subject, area, project, organisation, market, technology, place, profession, hobby, research question, or combination of topics.

The product should help a person answer:

- What changed?
- What is new?
- What is important?
- What sources are saying it?
- What evidence supports it?
- What should I look at next?
- What requires my attention now?

The core value is turning many changing information sources into a clear, user-controlled view without forcing the user into a single industry or editorial agenda.

## 2. Why Synoptic

“Synoptic” is a real word associated with seeing a subject as a whole and forming an overview from multiple perspectives. It communicates synthesis, breadth, and clarity without using a fabricated compound name or narrow category label.

The brand must remain:

- broad enough for any monitoring domain;
- credible for serious research and professional use;
- understandable internationally;
- easy to pronounce;
- suitable for a website, desktop app, server deployment, API, and mobile interface;
- extensible into product features such as Synoptic Workspaces, Synoptic Briefs, Synoptic Sources, and Synoptic Alerts.

The name is a product candidate, not a substitute for formal trademark, company-name, and domain clearance before launch.

## 3. Product vision

Build a free-first, open, cross-platform, self-hostable information workspace that lets each user define their own world of interest.

Synoptic should combine:

- source collection;
- source organisation;
- topic and entity tracking;
- change detection;
- deduplication;
- relevance ranking;
- optional summarisation;
- evidence and citation preservation;
- timelines;
- dashboards;
- alerts;
- saved searches;
- user-defined rules;
- optional external providers and API keys.

The platform must be genuinely useful without requiring a subscription, mandatory data provider, or paid API.

## 4. What Synoptic is not

Synoptic must not be designed as:

- a permanent conflict-news dashboard;
- a centrally editorialised news feed;
- a product that requires one expensive commercial intelligence database;
- a paywalled data broker;
- a black-box AI that hides source evidence;
- a dashboard with decorative widgets but no real data;
- a service that silently sends private user data to external AI providers;
- a platform that assumes every user wants the same topics.

Conflict monitoring can be one template, but it must be no more important than technology, local government, business, research, cybersecurity, climate, transport, education, entertainment, or any other user-defined subject.

## 5. Main user experience

### 5.1 First launch

The user can:

1. create a workspace;
2. choose a name and description;
3. enter subjects in natural language;
4. add keywords, phrases, entities, locations, domains, organisations, people, products, or technologies;
5. select free built-in sources;
6. optionally add a feed, website, API key, or private source;
7. choose update frequency;
8. choose how much processing and alerting they want;
9. see the first collected items and configure the dashboard.

A user should be able to start with only a topic and no account, paid service, or API key.

### 5.2 Workspaces

Every workspace is independent and can contain:

- topics;
- tracked entities;
- geographic areas;
- source groups;
- filters;
- rules;
- dashboard layouts;
- saved views;
- alert policies;
- notes;
- exports;
- sharing permissions.

Examples:

- “My local area”
- “Open-source security tools”
- “Companies I am researching”
- “A product launch”
- “A scientific field”
- “A political issue”
- “A specific building project”
- “Technology competitors”
- “My personal projects”
- “A hobby or sports team”
- “Any combination of the above”

### 5.3 Dashboard

The dashboard should be modular and user-controlled. Initial widgets:

- newest relevant items;
- what changed since the last visit;
- top developments;
- timeline;
- source distribution;
- topic/entity activity;
- geographic view where location data exists;
- duplicate and corroboration view;
- “why this matters” explanation;
- saved searches;
- watchlist;
- unresolved questions;
- source health;
- ingestion errors;
- alert history;
- notes and annotations.

Users can rearrange, hide, resize, duplicate, and configure widgets.

### 5.4 Item view

Each item should show:

- title;
- source;
- publication and collection time;
- original URL;
- extracted text or excerpt where legally permitted;
- detected topics, entities, and locations;
- relevance explanation;
- duplicate/related items;
- corroborating or contradicting sources;
- changes compared with earlier versions;
- confidence and provenance;
- user notes;
- export/share controls.

Synoptic must preserve a path back to the original source. AI-generated text must never replace evidence.

## 6. Core capabilities

### 6.1 Source ingestion

Built-in free-first connectors:

- RSS and Atom feeds;
- website pages;
- sitemaps;
- public press-release pages;
- public documentation pages;
- public blogs;
- public forums where access and terms permit;
- GitHub repositories, releases, issues, and commits through public pages or optional API access;
- public government portals;
- public scientific repositories and publication feeds;
- public datasets;
- email feeds where the user supplies access;
- local files and folders;
- manually pasted URLs and documents;
- user-created webhooks.

Connectors must have clear status, rate limits, last successful fetch, next fetch, failure reason, and source terms/limitations.

### 6.2 Normalisation

Every collected record should be converted into a common internal format:

- stable item ID;
- canonical URL;
- source ID;
- title;
- author or publisher;
- publication time;
- collection time;
- language;
- raw metadata;
- extracted text;
- content hash;
- media links;
- entities;
- locations;
- topics;
- provenance;
- licensing/access notes.

### 6.3 Deduplication and clustering

Synoptic should identify:

- exact duplicates;
- syndicated copies;
- near-duplicate articles;
- updates to an existing article;
- multiple reports about the same event;
- source disagreements;
- source chains and citations.

Users should be able to see both the concise cluster and the individual source records.

### 6.4 Relevance

Relevance must be configurable. The system should support:

- exact keywords;
- phrase matching;
- Boolean expressions;
- entity matching;
- location matching;
- source weighting;
- language filters;
- date windows;
- regular expressions for advanced users;
- inclusion and exclusion rules;
- “similar to this item”;
- user feedback such as relevant, irrelevant, and mute source.

The first version should work without an LLM. Embeddings and LLM ranking can be optional enhancements.

### 6.5 Summaries and analysis

Synoptic can provide:

- short summaries;
- multi-source briefings;
- timeline summaries;
- change summaries;
- comparison views;
- question answering over the user’s collected evidence;
- suggested follow-up searches;
- contradictions and uncertainty.

Every generated claim should link to the source items supporting it. The system should distinguish:

- directly observed source text;
- deterministic extraction;
- model-generated interpretation;
- user-entered notes;
- unverified inference.

### 6.6 Change detection

Useful change types include:

- new page;
- changed page;
- removed page;
- changed number or status;
- new release;
- new issue or commit;
- new publication;
- newly detected entity;
- change in source frequency;
- change in sentiment or language, if enabled;
- first appearance of a keyword;
- disappearance of a previously present term.

### 6.7 Alerts

Users can create alerts based on:

- new matching item;
- high-priority item;
- detected change;
- source outage;
- event cluster reaching a threshold;
- new entity relationship;
- scheduled digest;
- absence of expected updates.

Delivery options:

- in-app;
- email;
- webhook;
- generic HTTP callback;
- desktop notification;
- Matrix, Discord, Slack, or other integrations where the user supplies credentials;
- local notification through a self-hosted deployment.

Alerts should include the evidence link and explain why they fired.

## 7. Free-first data model

The most important product constraint is:

> Synoptic must remain fully functional without paid data subscriptions or mandatory API keys.

### 7.1 Free baseline

The free baseline should support:

- RSS/Atom;
- public web pages;
- sitemaps;
- manual sources;
- public repositories;
- public government and scientific feeds;
- local files;
- basic keyword and rule matching;
- deterministic deduplication;
- local storage;
- local dashboards;
- local exports;
- scheduled polling;
- email and webhook delivery configured by the user;
- optional local models.

No paid provider should be required for the basic product to work.

### 7.2 Optional provider model

Paid services and API keys are allowed, but optional and user-controlled.

Each provider must have:

- its own connector;
- explicit enable/disable state;
- key stored securely;
- cost/usage display where the provider exposes it;
- rate-limit handling;
- failure fallback to free sources;
- source attribution;
- exportable configuration;
- no hidden vendor lock-in.

Users may add their own keys for:

- commercial search;
- commercial news databases;
- LLMs;
- embeddings;
- translation;
- geocoding;
- maps;
- social platforms;
- email providers;
- collaboration tools;
- specialist industry data.

Paid sources should increase coverage or convenience, not unlock the basic product.

### 7.3 Avoiding paid data dependency

Synoptic should not promise “all information” or silently scrape sources in violation of terms. It should:

- respect robots.txt where applicable;
- respect source terms and rate limits;
- identify source licensing restrictions;
- store metadata and links when full-text storage is not permitted;
- support user-hosted connectors;
- provide a connector health and compliance record;
- make source removal straightforward;
- avoid redistributing content that Synoptic is not licensed to redistribute.

## 8. Local-first and privacy

Recommended default:

- local application or self-hosted server;
- local SQLite database for single-user installations;
- optional PostgreSQL for multi-user/server installations;
- encrypted secrets;
- no telemetry by default;
- explicit opt-in diagnostics;
- local processing where possible;
- configurable retention;
- delete/export all data;
- private workspaces remain private;
- API keys never appear in logs or client bundles.

The hosted version, if created later, should use the same open data and connector model rather than making the hosted service the only viable product.

## 9. Technical direction

### 9.1 Recommended stack

Backend:

- Python;
- FastAPI;
- Pydantic models;
- SQLAlchemy or SQLModel;
- SQLite initially;
- PostgreSQL for production multi-user deployments;
- async HTTP clients;
- background jobs through a clear queue/scheduler abstraction;
- Docker and Docker Compose;
- REST API plus WebSocket or Server-Sent Events for live updates.

Frontend:

- TypeScript;
- React;
- responsive web UI;
- accessible component system;
- PWA support;
- desktop packaging with Tauri;
- optional mobile wrapper or later native clients.

Deployment targets:

- local desktop;
- Linux headless server;
- Docker;
- Docker Compose;
- VPS;
- home server;
- NAS;
- Kubernetes later if justified;
- Windows, macOS, and Linux desktop packages;
- browser access from phones and tablets.

The web application must remain the primary interface so a headless server is a first-class deployment target.

### 9.2 Architecture principles

- connector plugins are isolated from core processing;
- ingestion is idempotent;
- source failures do not stop the whole system;
- processing jobs are observable and retryable;
- user data and provider credentials are separated;
- every derived result has provenance;
- API and UI use the same application services;
- no direct hidden calls from UI components to external providers;
- deterministic functionality remains available if AI services are disabled;
- free connectors are treated as production features, not demos.

### 9.3 Suggested service boundaries

- API and authentication;
- workspace service;
- source registry;
- connector runner;
- fetch/cache layer;
- parser and extractor;
- normalisation service;
- deduplication and clustering;
- relevance/rules engine;
- optional AI enrichment;
- alert and notification service;
- export service;
- scheduler;
- audit and health service.

A modular monolith is preferred initially. Split services only when real operational needs justify it.

## 10. Data and storage model

Core entities:

- User;
- Workspace;
- WorkspaceMember;
- Topic;
- Entity;
- Location;
- Source;
- SourceGroup;
- Connector;
- FetchJob;
- RawDocument;
- NormalisedItem;
- ItemVersion;
- Cluster;
- Relationship;
- Rule;
- Filter;
- Dashboard;
- Widget;
- Alert;
- Notification;
- ProviderCredential;
- Annotation;
- Export;
- AuditEvent.

The model must preserve historical versions and the relationship between a generated summary and the exact records it used.

## 11. Competitor landscape

Synoptic should learn from adjacent products without copying their positioning.

### 11.1 General monitoring and aggregation

1. **Feedly** — RSS/news aggregation, AI-assisted feeds, source and topic monitoring, with paid capabilities and provider limits.
2. **Inoreader** — RSS, websites, newsletters, monitoring rules, filters, and alerts; free and paid tiers.
3. **Google Alerts** — keyword-based web alerts delivered by Google’s own index.
4. **Talkwalker Alerts** — web/social monitoring alerts with a free entry product.
5. **NewsBlur** — RSS/news reading and filtering, with self-hosting/open-source elements.
6. **FreshRSS** — self-hosted RSS reader; strong privacy and free operation but narrower than Synoptic.
7. **Miniflux** — lightweight self-hosted RSS reader; intentionally focused rather than broad intelligence.
8. **Newsboat/NetNewsWire** — local/open feed readers that rely on feeds and do not provide a complete intelligence workspace.
9. **Visualping** — webpage change detection with user-defined pages and paid limits.
10. **Distill.io** — page monitoring and change alerts with local/browser/server options and paid limits.

### 11.2 Commercial intelligence and monitoring

11. **Meltwater** — commercial media/social monitoring using licensed and indexed data.
12. **Brandwatch** — commercial consumer/social intelligence using platform and licensed data.
13. **Mention** — brand and keyword monitoring across web and social sources.
14. **AlphaSense** — commercial market and research intelligence using licensed content and proprietary search.
15. **Factiva** — licensed news and business information from Dow Jones and partner sources.
16. **Bloomberg Terminal** — paid proprietary financial, market, news, and analytics data.
17. **Event Registry** — structured global news/event data with API access and commercial plans.
18. **GDELT** — large public global news/event data project with open access and technical limitations.
19. **Morrow** — personal intelligence monitoring across companies, technologies, markets, and questions; a close conceptual reference for continuous monitoring and evidence-linked synthesis.
20. **Obsidian/Notion-style research workspaces** — user-controlled notes and knowledge systems that can be extended with feeds, plugins, and automations but do not natively provide Synoptic’s full ingestion-to-alert pipeline.

### 11.3 Competitive distinction

Synoptic should differentiate by combining:

- arbitrary user-defined scope;
- free-first operation;
- self-hosting;
- optional bring-your-own-key providers;
- source and evidence transparency;
- modular dashboards;
- deterministic operation without AI;
- configurable automation;
- local and server deployment;
- one system spanning feeds, web pages, documents, repositories, APIs, and user data.

Synoptic is not trying to be the largest licensed news database. It is the user’s configurable information operating layer.

## 12. Product modes

The same platform can offer templates without forcing a fixed identity:

- research workspace;
- local area monitor;
- company/market monitor;
- product and competitor monitor;
- project monitor;
- cybersecurity and technology monitor;
- academic/scientific monitor;
- public policy monitor;
- media monitor;
- personal knowledge monitor;
- software repository monitor;
- event monitor;
- custom blank workspace.

Templates should be optional presets that users can edit completely.

## 13. Search and discovery

Search should work across:

- collected titles;
- extracted content;
- entities;
- locations;
- source metadata;
- tags;
- notes;
- saved queries;
- historical versions;
- clusters;
- relationships.

Advanced users should be able to write query expressions. New users should be able to describe what they want in plain language and then inspect/edit the generated rules.

## 14. Explainability and trust

Every important result should answer:

- Where did this come from?
- When was it published?
- When did Synoptic collect it?
- Why does it match my workspace?
- What other sources support it?
- Is it duplicated or syndicated?
- What is directly observed versus inferred?
- What may be missing?
- What provider or model generated this explanation?

The product should show uncertainty rather than invent confidence.

## 15. Exports and interoperability

Users must be able to export:

- JSON;
- CSV;
- Markdown;
- HTML;
- PDF;
- RSS/Atom feeds;
- OPML for feed lists;
- database backup;
- workspace configuration;
- source and evidence bundles.

Potential integrations:

- GitHub;
- email;
- calendars;
- task managers;
- Obsidian;
- Notion;
- Matrix;
- Slack;
- Discord;
- generic webhooks;
- local scripts and command-line tools.

Integrations must remain optional.

## 16. Accessibility and internationalisation

The UI should support:

- keyboard navigation;
- screen readers;
- high contrast;
- light and dark themes;
- responsive layouts;
- reduced motion;
- multiple languages;
- time-zone aware timestamps;
- locale-aware dates and numbers;
- right-to-left layout later.

## 17. Security requirements

- secure secret storage;
- authentication and session protection;
- role-based workspace access;
- CSRF and injection protection;
- SSRF protection for URL fetching;
- outbound request restrictions;
- safe HTML sanitisation;
- file upload validation;
- rate limits;
- audit logs;
- safe webhook handling;
- encrypted backups where configured;
- no secret leakage in error messages;
- clear separation between user-requested fetches and server administration.

## 18. Initial MVP

The MVP should be useful without paid services:

1. local single-user installation;
2. responsive web UI;
3. workspace creation;
4. RSS/Atom ingestion;
5. public webpage monitoring;
6. keyword/entity/location rules;
7. source groups;
8. deduplication;
9. relevance ranking;
10. timeline;
11. dashboard widgets;
12. item evidence view;
13. scheduled refresh;
14. email/webhook alerts;
15. Markdown/JSON/CSV export;
16. Docker deployment;
17. SQLite storage;
18. health and error view;
19. optional LLM provider configuration;
20. complete setup documentation.

## 19. Later phases

### Phase 1 — Foundation

- repository structure;
- backend API;
- frontend shell;
- database migrations;
- configuration;
- authentication;
- workspace model;
- Docker development environment;
- CI.

### Phase 2 — Free ingestion

- RSS/Atom;
- webpage fetcher;
- sitemap support;
- manual URL import;
- source registry;
- scheduler;
- retries;
- rate limits;
- source health.

### Phase 3 — Intelligence pipeline

- extraction;
- normalisation;
- canonical URLs;
- content hashes;
- deduplication;
- clustering;
- rule engine;
- relevance scoring;
- timeline.

### Phase 4 — User product

- dashboard builder;
- saved views;
- item detail;
- annotations;
- exports;
- notifications;
- search;
- filters;
- onboarding.

### Phase 5 — Optional AI

- local model support;
- BYOK LLMs;
- embeddings;
- summaries;
- multi-source briefings;
- Q&A over evidence;
- contradiction and uncertainty views;
- provider cost/usage tracking.

### Phase 6 — Connectors and scale

- GitHub;
- public datasets;
- scientific sources;
- government portals;
- email;
- webhooks;
- commercial providers;
- PostgreSQL;
- multi-user workspaces;
- desktop packaging;
- mobile/PWA improvements.

### Phase 7 — Hardening and release

- security review;
- privacy review;
- accessibility audit;
- performance tests;
- connector compliance documentation;
- backup/restore;
- upgrade and migration procedures;
- signed releases;
- public documentation;
- examples and workspace templates.

## 20. Success criteria

Synoptic is successful when a new user can:

- install it without paying for data;
- create a custom monitoring workspace in minutes;
- add free sources;
- receive useful updates;
- understand why each item was shown;
- inspect the original evidence;
- customise the dashboard;
- export their data;
- run it locally or on a headless server;
- add paid providers only when they choose;
- keep using the product if every paid provider is disabled.

## 21. Principles to protect

1. User-defined scope comes first.
2. Free functionality must be real, not a trial.
3. Paid providers are optional accelerators.
4. Evidence is more important than polished AI prose.
5. Source failures must be visible and recoverable.
6. The platform must work without a hosted control plane.
7. No hidden data lock-in.
8. No fixed conflict-news identity.
9. No invented certainty.
10. Build a durable information system, not a collection of decorative dashboard cards.

## 22. Immediate next steps

1. Replace the minimal README with a clear Synoptic product overview.
2. Create the initial application structure using the recommended stack.
3. Define the database schema and connector interface.
4. Implement one free RSS connector end to end.
5. Implement public webpage monitoring.
6. Add a minimal workspace and dashboard UI.
7. Add deterministic matching and deduplication.
8. Add evidence-linked item views.
9. Add Docker/headless deployment.
10. Add tests for ingestion, normalisation, deduplication, rules, scheduling, and exports.
11. Add optional provider configuration only after the free baseline works.
12. Revisit trademark and domain clearance before public marketing.

This document is the authoritative brainstorming baseline for Synoptic. New ideas should be added without weakening the free-first, user-defined, evidence-preserving, self-hostable product direction.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 4: CAPABILITIES_AND_PRODUCT_PILLARS.md

Original path: CAPABILITIES_AND_PRODUCT_PILLARS.md

BEGIN COMPLETE SOURCE COPY

# Synoptic Capability Map and Product Pillars

This document consolidates the additional capabilities required to make Synoptic a complete information, research, monitoring, verification, and publishing platform.

Synoptic must not stop at collecting feeds. It should help users discover information, understand relationships, verify claims, collaborate, take action, and publish defensible results.

## 1. Knowledge graph

Synoptic should connect:

- people;
- organisations;
- companies;
- products;
- technologies;
- places;
- countries;
- incidents;
- events;
- ideas;
- documents;
- videos;
- audio;
- images;
- claims;
- sources;
- projects;
- repositories;
- research questions.

The graph should support:

- entity pages;
- relationships;
- aliases;
- historical changes;
- source-backed relationships;
- confidence;
- relationship timelines;
- user corrections;
- graph visualisation;
- search and filtering.

No relationship should be presented as fact without evidence or a clear indication that it is inferred.

## 2. Event and incident engine

Synoptic should detect when multiple observations describe the same event.

The event engine should:

- cluster related observations;
- identify first reports;
- track updates;
- maintain chronology;
- detect changes in status;
- identify affected entities and locations;
- record source agreement and disagreement;
- attach evidence;
- identify stale or superseded claims;
- create an incident workspace when requested;
- close or archive incidents without destroying history.

An event may be created automatically as a suggestion, but users must control whether it becomes a formal incident.

## 3. Verification system

Every important item, claim, and event should have a verification view.

The verification view should show:

- original source;
- publication time;
- collection time;
- source type;
- first known appearance;
- related sources;
- corroborating sources;
- contradicting sources;
- source history;
- content changes;
- evidence location;
- confidence;
- uncertainty;
- reviewer notes;
- whether the claim is extracted, inferred, user-entered, or unresolved.

Verification must not be reduced to a simplistic numerical score. The evidence behind the assessment matters more than a single label.

## 4. Automatic source discovery

Synoptic should discover sources from a user's natural-language request.

The discovery process should:

1. parse the user's intent;
2. extract topics, entities, locations, dates, and relationships;
3. expand terminology and aliases;
4. identify relevant source classes;
5. search public catalogs and direct source links;
6. discover RSS, Atom, JSON, sitemaps, channels, podcasts, repositories, papers, datasets, and official pages;
7. score source candidates;
8. recommend or automatically add high-confidence sources;
9. show why each source was chosen;
10. allow the user to approve, remove, or replace sources.

The system must never silently add an unknown paid provider or hide source limitations.

## 5. Rules and automation engine

Users should be able to define rules in plain language or an advanced rule editor.

Examples:

- alert me when this company is mentioned;
- ignore these sources;
- notify me when this page changes;
- create an incident when three independent sources report the same event;
- alert me when a tracked topic appears in a video transcript;
- generate a daily briefing;
- save all items mentioning this entity;
- send high-priority items to a webhook;
- open a research task when a claim is contradicted;
- pause alerts during a defined time period;
- escalate an item if it remains unresolved.

Rules should support:

- keyword and phrase matching;
- Boolean logic;
- entity matching;
- location matching;
- source matching;
- modality matching;
- time windows;
- event thresholds;
- confidence thresholds;
- inclusion and exclusion rules;
- actions;
- schedules;
- user feedback.

Automation must be observable. Every triggered rule should show what caused it and what action was taken.

## 6. Research workspace

A research workspace should include:

- research questions;
- source inbox;
- saved evidence;
- notes;
- annotations;
- claims;
- hypotheses;
- timelines;
- entities;
- relationships;
- contradictions;
- tasks;
- review states;
- citations;
- report drafts;
- exports.

Research workspaces should support both manual and assisted research. AI can help with discovery, extraction, transcription, comparison, and drafting, but the original material remains authoritative.

## 7. Collaboration

Synoptic should support individual and team work.

Collaboration features should include:

- shared workspaces;
- roles and permissions;
- workspace invitations;
- reviewer assignments;
- comments;
- mentions;
- evidence review;
- claim approval;
- report approval;
- task assignments;
- activity history;
- version history;
- audit logs;
- private notes;
- publication permissions.

Suggested roles:

- owner;
- administrator;
- researcher;
- reviewer;
- contributor;
- viewer;
- source recipient;
- external guest.

Sensitive whistleblowing workspaces require stricter roles and isolated tenant boundaries.

## 8. Reports and publishing

Users should be able to produce:

- Markdown reports;
- HTML reports;
- PDF reports;
- briefing documents;
- timelines;
- evidence bundles;
- source lists;
- annotated documents;
- JSON exports;
- CSV exports;
- public dashboards;
- private briefings;
- recurring digests;
- machine-readable feeds.

Publishing must be deliberate. Nothing from a private workspace or whistleblowing case should become public automatically.

Reports should preserve:

- citations;
- evidence links;
- timestamps;
- source identity;
- confidence;
- uncertainty;
- generated-content labels;
- revision history.

## 9. Offline and intermittent connectivity

Synoptic should work when connectivity is unreliable or restricted.

Required capabilities:

- local cache;
- offline search;
- offline annotations;
- local timelines;
- encrypted exports;
- delayed synchronisation;
- queued uploads;
- remote collectors;
- resumable transfers;
- source staleness indicators;
- conflict resolution;
- local-only workspaces.

The user must be able to continue researching with already-collected material even when every external source is unavailable.

## 10. Plugin ecosystem

Synoptic should have a documented plugin interface.

Plugins may provide:

- source connectors;
- media processors;
- document parsers;
- OCR engines;
- speech-to-text engines;
- entity extractors;
- enrichment services;
- local models;
- external providers;
- alert destinations;
- dashboard widgets;
- export formats;
- automation actions;
- visualisations;
- command-line tools.

Plugins must declare:

- permissions;
- network access;
- files accessed;
- credentials required;
- data retained;
- output types;
- licensing;
- version compatibility.

Users must be able to disable, remove, and inspect plugins.

## 11. Personal data sources

Synoptic should support user-controlled personal sources:

- browser bookmarks;
- browser extension captures;
- email;
- newsletters;
- calendars;
- notes;
- local folders;
- saved files;
- task systems;
- chat exports;
- reading lists;
- personal databases;
- command-line imports.

Personal sources must remain private by default and must not be sent to external AI providers without explicit configuration.

## 12. Local AI

AI must remain optional.

Synoptic should support local models for:

- summarisation;
- classification;
- embeddings;
- entity extraction;
- OCR;
- translation;
- transcription;
- image analysis;
- video analysis;
- report drafting;
- question answering over local evidence.

The platform must continue to work with AI disabled using deterministic ingestion, matching, indexing, search, deduplication, timelines, and exports.

External model providers must use explicit user-supplied credentials and display the provider used for each operation.

## 13. Source quality controls

Synoptic should help users understand source quality without pretending to produce objective truth.

Source controls should include:

- first-party versus secondary-source labels;
- publisher identity;
- source transparency;
- geographic scope;
- language;
- update history;
- correction history where available;
- technical reliability;
- duplicate and syndication detection;
- source diversity;
- user feedback;
- source-specific access limitations;
- known paywall or authentication requirements.

The platform should avoid allowing one high-volume source to dominate simply because it publishes more frequently.

## 14. Privacy-preserving profiles

Synoptic should separate different identities and contexts.

Possible profiles:

- personal;
- professional;
- research;
- anonymous research;
- whistleblowing recipient;
- team;
- public publisher.

Each profile should have separate:

- credentials;
- source history;
- alerts;
- preferences;
- workspaces;
- exports;
- telemetry settings;
- retention policies.

A user should be able to create a private research workspace without exposing the subject of their research to a central service.

## 15. Public and private publishing

A workspace may be:

- private;
- shared with selected collaborators;
- shared with an organisation;
- published as a read-only dashboard;
- published as a recurring report;
- exposed through an API;
- exported as a static evidence package.

Public publishing must allow the owner to select exactly what is exposed:

- sources;
- items;
- summaries;
- evidence;
- names;
- locations;
- timestamps;
- annotations;
- attachments.

Private source material and whistleblower identity must never be included accidentally.

## 16. Notifications and actionability

Synoptic should not only inform users; it should help them act.

Notification channels may include:

- in-app;
- email;
- desktop notifications;
- webhooks;
- Matrix;
- Slack;
- Discord;
- task systems;
- calendar events;
- local scripts.

Notifications should support:

- immediate alerts;
- batched alerts;
- daily briefings;
- weekly briefings;
- quiet hours;
- escalation;
- acknowledgement;
- snoozing;
- deduplication;
- severity;
- evidence links;
- direct links to the relevant workspace or research question.

## 17. Security and governance

The platform requires:

- secure credential storage;
- workspace isolation;
- role-based permissions;
- audit logs;
- encryption;
- safe file handling;
- SSRF protection;
- outbound request controls;
- secret redaction;
- retention policies;
- backup controls;
- deletion workflows;
- plugin permissions;
- source-route visibility;
- incident response procedures.

High-risk modes such as whistleblowing require separate infrastructure, threat modelling, independent audits, and no claims of perfect anonymity.

## 18. Implementation order

Before the dashboard, implement:

1. universal observation and evidence model;
2. connector interface and registry;
3. source discovery engine;
4. scheduler and job system;
5. source health and access-resilience layer;
6. event and clustering engine;
7. entity and relationship model;
8. Follow, Research, Incident, Field, and Idea models;
9. claims, annotations, timelines, and contradictions;
10. rules and automation;
11. alerts and recurring briefings;
12. secure exports;
13. local document and media ingestion;
14. collaboration and permissions;
15. whistleblowing isolation;
16. plugin interface;
17. comprehensive tests and migration tooling;
18. dashboard and visual workspace.

## 19. Complete product definition

Synoptic should become:

> A user-controlled system for discovering, monitoring, researching, verifying, organising, collaborating on, and publishing information from any source or medium.

It should work for a single person, a research team, a newsroom, an NGO, a company, a public-interest organisation, or a self-hosted private installation.

It must remain:

- free-first;
- self-hostable;
- evidence-preserving;
- modality-neutral;
- source-agnostic;
- extensible;
- privacy-conscious;
- usable without paid APIs;
- useful without AI;
- transparent about uncertainty;
- resilient when networks or sources fail.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 5: CONFLICT_SITUATIONAL_AWARENESS.md

Original path: CONFLICT_SITUATIONAL_AWARENESS.md

BEGIN COMPLETE SOURCE COPY

# Conflict Situational Awareness Mode

Synoptic may provide public-source situational awareness for users operating in unstable, conflict-affected, disaster-affected, or restricted environments.

The purpose is to help a user understand their surroundings and make informed personal, journalistic, humanitarian, logistical, or organisational decisions.

It is not a targeting, strike-planning, or combat-command system.

## Intended users

- journalists;
- humanitarian workers;
- civilian travellers;
- researchers;
- emergency responders;
- aid organisations;
- local communities;
- security and risk teams;
- authorised personnel seeking non-operational situational awareness.

## User question

A user should be able to ask:

- What is happening around me?
- Which incidents were recently reported?
- Which roads, crossings, airports, or services are disrupted?
- What hazards have been reported?
- Which actors are publicly associated with the area?
- How old and reliable is each report?
- What official advisories apply?
- Where are hospitals, shelters, aid points, and communications?
- What information is missing or contradictory?
- What has changed since my last update?

## Area and route awareness

The user can define:

- current area;
- destination;
- route;
- radius;
- country or region;
- points of interest;
- operating area;
- places to monitor;
- time window.

Synoptic can then show:

- recent public incidents;
- official warnings;
- road and border status;
- service availability;
- weather and natural hazards;
- communications status;
- public infrastructure changes;
- humanitarian developments;
- source coverage;
- uncertainty and staleness.

Any route presentation must be based on public closures, official advisories, mapped hazards, and user-defined constraints. It must not optimise combat movement, evasion, attack, or engagement.

## Conflict overview

The platform may show:

- broad areas where conflict incidents have been reported;
- delayed event locations;
- historical changes;
- public descriptions of actors and factions;
- publicly reported areas of influence at coarse resolution;
- event types;
- civilian impact;
- infrastructure damage;
- displacement;
- humanitarian access;
- source disagreement.

The default should avoid publishing precise, current locations of vulnerable people, units, facilities, or sensitive infrastructure.

## Risk layers

Possible layers include:

- armed-conflict incidents;
- explosions or reported attacks;
- civil unrest;
- crime;
- abduction or kidnapping warnings;
- unexploded ordnance and mine warnings;
- wildfire;
- flood;
- earthquake;
- storm;
- disease outbreaks;
- infrastructure failures;
- power and water disruptions;
- communications outages;
- road and bridge closures;
- border and checkpoint status where publicly verified;
- official travel advisories;
- medical access;
- shelter availability.

Every layer must display:

- source;
- collection time;
- event time;
- confidence;
- geographic precision;
- last verification;
- status;
- known limitations.

## Decision-support brief

For a selected area or journey, Synoptic should create a brief containing:

- current situation;
- recent changes;
- major reported risks;
- affected services;
- official advisories;
- source diversity;
- conflicting information;
- data gaps;
- map;
- timeline;
- emergency contacts;
- hospitals and shelters;
- communications options;
- last update time.

It must not state that an area or route is safe. It should state what is known, what is uncertain, and what has not been verified.

## Private and secure workspaces

Organisations may require private situational-awareness workspaces with:

- role-based access;
- MFA;
- hardware security keys;
- encryption;
- tenant isolation;
- audit logs;
- secure exports;
- revocable access;
- device/session management;
- controlled source lists;
- remote wipe of local caches;
- offline encrypted packages.

These controls protect the workspace and its users. They do not add tactical combat functionality.

## Alerts

Users may receive alerts for:

- new incidents near a chosen area;
- official warnings;
- route or border changes;
- service closures;
- weather or natural hazards;
- communications changes;
- humanitarian updates;
- source contradictions;
- data becoming stale.

Alerts must include:

- what changed;
- where;
- when;
- source;
- confidence;
- expected impact;
- link to evidence.

## Offline and restricted-connectivity operation

The mode should support:

- offline maps;
- cached advisories;
- delayed synchronisation;
- low-bandwidth text mode;
- compressed media;
- SMS or email gateways where configured;
- remote collectors;
- alternate network routes;
- queued reports;
- local encrypted storage.

## Explicit exclusions

This mode must not provide:

- target selection;
- strike planning;
- weapon employment;
- combat route optimisation;
- real-time tactical unit tracking;
- engagement recommendations;
- attack timing;
- battlefield command and control;
- assistance evading detection during combat;
- unauthorised access to restricted systems.

## Product definition

Conflict Situational Awareness Mode helps users understand a changing environment and make informed decisions from public, user-provided, and authorised sources while preserving provenance, uncertainty, and data age.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 6: DASHBOARD_MODES.md

Original path: DASHBOARD_MODES.md

BEGIN COMPLETE SOURCE COPY

# Synoptic Dashboard Modes

Synoptic will provide three dashboard tabs that operate on the same workspace data.

The tabs are different ways to understand the same information. They are not separate products, databases, or collection systems.

## Tab 1: Command Center

Purpose: maximum situational awareness and fast monitoring.

Best for:

- live monitoring;
- active incidents;
- operations;
- alerts;
- rapidly changing subjects;
- high-volume source collections.

Primary panels:

- evidence stream;
- event and alert queue;
- tracked-topic metrics;
- active alerts;
- live sources;
- source health;
- priority filters;
- key-development timeline;
- processing status;
- ingestion failures.

Characteristics:

- dense layout;
- compact cards;
- priority and severity markers;
- fast filters;
- real-time updates;
- visible system health;
- minimal writing space;
- direct links to evidence.

## Tab 2: Research Desk

Purpose: deep investigation, analysis, comparison, and writing.

Best for:

- research projects;
- OSINT investigations;
- academic work;
- incident analysis;
- claim verification;
- building reports;
- collaborative review.

Primary panels:

- project tree;
- research questions;
- claims;
- evidence;
- citations;
- source inspector;
- timeline;
- notes;
- contradictions;
- tasks;
- draft report;
- entity relationships.

Characteristics:

- spacious reading layout;
- evidence-first cards;
- annotation tools;
- source provenance;
- claim status;
- side-by-side comparison;
- reviewer comments;
- report drafting.

## Tab 3: Modular World View

Purpose: a flexible overview that users can configure into any workspace.

Best for:

- first-run World Now;
- broad fields;
- personal monitoring;
- mixed-media workspaces;
- executive overview;
- local-area views;
- technology or market monitoring.

Available widgets:

- world or local map;
- latest activity;
- live video/audio source;
- topic activity;
- source grid;
- entity activity;
- timeline;
- trend chart;
- alert list;
- watchlist;
- source health;
- saved searches;
- briefing;
- research questions;
- event clusters;
- media gallery;
- document activity.

Characteristics:

- draggable widgets;
- resizable panels;
- saved layouts;
- user-defined columns;
- optional map;
- multiple live sources;
- broad overview;
- widgets can be added, removed, duplicated, or hidden.

## Shared workspace state

All tabs share:

- workspace;
- sources;
- source groups;
- observations;
- evidence;
- entities;
- topics;
- events;
- incidents;
- claims;
- annotations;
- timelines;
- alerts;
- saved searches;
- filters;
- permissions;
- notes;
- tasks;
- reports.

Changing a filter in one tab may optionally carry across the other tabs. Users can choose whether filters are:

- workspace-wide;
- tab-specific;
- view-specific;
- temporary.

## Tab bar

The primary workspace navigation should show:

- Command Center;
- Research Desk;
- World View.

Additional workspace navigation may include:

- Sources;
- Entities;
- Timeline;
- Evidence;
- Reports;
- Alerts;
- Settings.

The active tab must always be visible. The interface should remember the last selected tab for each workspace.

## URL and sharing behavior

Each view should have a stable URL:

- /workspace/:id/command
- /workspace/:id/research
- /workspace/:id/world

Users should be able to share a specific view when permissions allow it.

Public dashboards may expose only the World View or a deliberately published Command Center. Research Desk should be private by default because it may contain working notes, hypotheses, and sensitive evidence.

## Responsive behavior

On desktop:

- tabs are visible in the workspace header;
- panels use multi-column layouts;
- widgets can be resized and rearranged.

On tablet:

- secondary panels collapse into drawers;
- the central content remains primary;
- Command Center can switch between two-column and single-column modes.

On phone:

- tabs remain accessible;
- panels become stacked cards;
- the user can prioritise a compact feed, alerts, timeline, or live source;
- Research Desk uses bottom sheets for evidence and source inspection;
- Modular World View uses a vertical widget stream.

## Customisation

Users can:

- change the default tab;
- save a layout per workspace;
- save multiple named layouts;
- duplicate a layout;
- share a layout;
- import a layout;
- reset a layout;
- pin widgets;
- hide widgets;
- resize widgets;
- change density;
- choose light or dark theme;
- set compact or comfortable reading mode.

## Design rule

The three tabs must feel like three working modes of one serious platform:

- Command Center shows what requires attention now.
- Research Desk helps understand and verify.
- Modular World View lets the user shape the overview.

No information should be trapped in one tab. Every item must be reachable through search, evidence, and the relevant workspace views.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 7: DISCOVERY_AND_FIRST_RUN.md

Original path: DISCOVERY_AND_FIRST_RUN.md

BEGIN COMPLETE SOURCE COPY

# Source Discovery and First-Run Experience

## Product requirement

Synoptic must automatically discover and assemble relevant sources and material based on what a user wants to follow or research.

The user should not need to know the names of feeds, publishers, APIs, channels, or databases before getting started.

The user can say:

- “Keep me updated on battery technology.”
- “Research this incident.”
- “Follow AI coding tools.”
- “Track what is happening in my city.”
- “Follow this scientific field.”
- “Watch this company and its competitors.”
- “Research this idea across articles, videos, podcasts, and papers.”

Synoptic translates that request into a transparent monitoring and research configuration.

## Intent-to-source discovery

When the user defines a subject, Synoptic should:

1. identify the subject type;
2. extract topics, entities, locations, dates, and relationships;
3. expand terminology with synonyms, abbreviations, translations, and related concepts;
4. identify useful source classes;
5. discover candidate sources;
6. score candidates for relevance, authority, freshness, diversity, accessibility, and duplication;
7. automatically add safe high-confidence sources;
8. recommend uncertain sources for user approval;
9. show the user what was added and why;
10. begin collection immediately.

The system must never silently add opaque or paid sources.

Each discovered source should show:

- name;
- URL;
- source type;
- modality;
- language;
- geographic scope;
- reason it was selected;
- expected update frequency;
- access requirements;
- licensing or availability notes;
- whether it is automatically followed or awaiting approval.

## Discovery layers

### Layer 1: direct source discovery

- RSS and Atom autodiscovery;
- HTML link tags;
- sitemap discovery;
- JSON feeds;
- podcast feeds;
- YouTube channels and playlists;
- public publisher pages;
- official organisation pages;
- public repository pages;
- public scientific repositories;
- government portals;
- public datasets.

### Layer 2: source catalogs

Synoptic can maintain an editable catalog of public sources organised by:

- topic;
- country;
- language;
- source type;
- modality;
- organisation;
- field;
- reliability metadata;
- update frequency.

The catalog must be inspectable, exportable, and replaceable. It must not be the only way to use Synoptic.

### Layer 3: public search and indexes

Optional connectors may use:

- public search feeds;
- news indexes;
- web search APIs;
- academic indexes;
- repository search;
- video search;
- podcast search;
- user-provided search providers.

Paid search providers must be optional. The free baseline should still discover sources through direct URLs, public feeds, catalogs, and source-provided links.

### Layer 4: related-source discovery

Once a user follows a source, Synoptic can identify:

- linked sources;
- cited sources;
- referenced organisations;
- related feeds;
- related channels;
- related podcasts;
- related repositories;
- recurring authors;
- related terminology.

The user should be able to accept or reject these suggestions.

### Layer 5: user-provided material

Users can supply:

- a URL;
- a file;
- a folder;
- a feed;
- a channel;
- a newsletter;
- an API;
- a repository;
- a webhook;
- a live source;
- a note or question.

User-provided material has priority over automatic discovery.

## Source selection and ranking

Source ranking should consider:

- direct relevance to the user's request;
- authority and first-party status;
- source transparency;
- geographic and language relevance;
- freshness;
- update frequency;
- source stability;
- duplicate coverage;
- diversity of perspectives;
- accessibility;
- licensing and access constraints;
- user feedback;
- previous usefulness.

No single source should dominate an automatically created workspace merely because it publishes frequently.

The system should deliberately include a useful mixture of:

- first-party sources;
- specialist sources;
- independent reporting;
- primary documents;
- research sources;
- local sources;
- different geographic perspectives where applicable.

## First-run experience

On first launch, Synoptic should show useful information immediately while still asking the user what they care about.

### Step 1: useful default

Create a temporary or permanent starter workspace called **World Now**.

It contains:

- major current global events;
- a continuously updated world activity feed;
- important developments by region;
- source diversity indicators;
- a live media panel;
- a short explanation of how events were ranked;
- a clear link to customise or replace the workspace.

### Step 2: personalisation

Ask the user what they want to follow:

- subjects;
- locations;
- languages;
- fields;
- organisations;
- people;
- technologies;
- projects;
- incidents;
- preferred source types;
- preferred media types;
- update frequency;
- alert intensity.

The user can skip this and continue with World Now.

### Step 3: automatic source assembly

Synoptic discovers and adds an initial source set based on the user's answers.

The user sees a review screen:

- sources automatically selected;
- sources recommended;
- sources requiring credentials;
- sources unavailable in the user's region;
- paid providers, clearly marked;
- free alternatives;
- source diversity summary.

### Step 4: first collection

Synoptic begins collecting immediately and shows:

- collection progress;
- active sources;
- source failures;
- first matching items;
- why each item was selected;
- when the next update will occur.

## World Now event ranking

“Most important events in the world” must not be treated as an unexplained editorial truth.

The default ranking should combine signals such as:

- recency;
- number of independent sources;
- source authority;
- geographic impact;
- number of affected entities;
- event velocity;
- official confirmations;
- persistence across time;
- user locale;
- source diversity;
- public-interest indicators;
- corroboration;
- uncertainty.

The UI must label this as a generated ranking and allow the user to change the weighting.

The default view should include regional diversity so that the most frequently published English-language stories do not completely define the world view.

Possible default sections:

- World overview;
- Europe;
- Middle East;
- Africa;
- Asia-Pacific;
- Americas;
- Economy and markets;
- Science and technology;
- Climate and environment;
- Health;
- Culture and society.

The user can remove, reorder, rename, or replace every section.

## Live media

The first-run dashboard may include a live media panel, but Synoptic must treat live video and audio as external sources with their own rights and availability.

For an official broadcaster such as Al Jazeera, the safest default behavior is:

- link to the broadcaster's official live page;
- use an officially authorised player or embed only where permitted;
- preserve the source identity and branding;
- show regional availability;
- do not copy, restream, record, scrape, or redistribute the broadcast;
- do not assume the stream is available in every country;
- provide alternative official live sources where available;
- allow the user to remove or replace the live source.

Al Jazeera currently provides an official live page and a separate live audio page, but its terms restrict unauthorised copying, scraping, redistribution, and framing. Synoptic should therefore use an official link or explicitly authorised integration rather than attempting to proxy or restream the broadcast.

The live panel should support a generic provider model:

- provider name;
- official URL;
- player/embed URL only when authorised;
- modality;
- language;
- region availability;
- current status;
- schedule;
- fallback sources;
- user enable/disable state.

A default source such as Al Jazeera is an example of a useful starter source, not a permanent editorial commitment or a product dependency.

## Default source diversity

World Now should not depend on one broadcaster.

A balanced starter configuration should be able to include:

- international broadcasters;
- public broadcasters;
- official government and institutional sources;
- wire and press sources where accessible;
- regional publishers;
- local sources;
- scientific and data sources;
- public emergency and weather services;
- official live audio/video sources.

Some sources may be unavailable because of licensing, geography, paywalls, or API requirements. Synoptic should show this clearly and offer alternatives.

## Automatic follow after discovery

When the user accepts a source set, Synoptic creates a follow configuration with:

- generated query;
- source list;
- topic list;
- entity list;
- location list;
- exclusions;
- modality preferences;
- alert rules;
- update schedule;
- source-discovery history.

The user can edit every part of it.

Automatic discovery should remain active. If Synoptic finds a strong new source later, it should recommend it instead of silently subscribing unless the user has explicitly enabled automatic source addition.

## Failure behavior

If automatic discovery cannot find enough sources:

- explain what was searched;
- show the sources that were found;
- identify missing source classes;
- offer manual URL/feed entry;
- suggest optional provider keys;
- keep the workspace functional with the available sources.

If one source fails:

- preserve existing data;
- mark the source degraded;
- retry according to policy;
- show the failure;
- continue processing every other source.

## Acceptance criteria

The first-run experience is successful when a user can:

1. open Synoptic and see a useful global overview;
2. watch or open an official live source;
3. describe a subject in natural language;
4. receive automatically discovered source recommendations;
5. understand why each source was chosen;
6. start collecting without a paid account or API key;
7. customise the source set;
8. follow the subject continuously;
9. switch into research mode;
10. inspect the original evidence behind every important result.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 8: FIELD_AND_EMERGENCY_MODE.md

Original path: FIELD_AND_EMERGENCY_MODE.md

BEGIN COMPLETE SOURCE COPY

# Synoptic Field and Emergency Mode

Synoptic should provide a dedicated operating mode for people living, working, researching, or responding in:

- war zones;
- disaster zones;
- conflict-affected areas;
- areas under occupation or blockade;
- regions with censorship or network disruption;
- refugee and displacement settings;
- wildfire, flood, earthquake, storm, or volcanic-risk areas;
- public-health emergencies;
- infrastructure failures;
- remote or low-connectivity areas.

This mode must be useful to civilians, local communities, journalists, humanitarian workers, researchers, emergency coordinators, and trusted organisations.

It must not present itself as a guaranteed safety system. Every alert and status must show its source, age, confidence, and limitations.

## 1. Field mode interface

Field Mode should provide a fast, low-bandwidth interface with:

- current alerts;
- local map;
- last known source update;
- incident timeline;
- safe-service directory;
- route and road status;
- shelter and aid locations;
- medical facilities;
- water and food points;
- power and communications status;
- live audio/video sources;
- community reports;
- offline data status;
- battery and bandwidth mode;
- emergency contacts;
- language switcher;
- one-tap report submission.

The interface must remain usable on older phones and small screens.

## 2. Low-bandwidth and offline-first operation

Field Mode should work when connectivity is slow, expensive, intermittent, or absent.

Required capabilities:

- text-first mode;
- compressed images;
- optional video loading;
- audio-only mode;
- progressive synchronisation;
- resumable downloads;
- queued submissions;
- local encrypted cache;
- offline maps;
- offline source lists;
- offline alerts;
- offline notes;
- delayed evidence upload;
- local search;
- battery-saving mode;
- data-budget controls;
- Wi-Fi-only media option;
- source priority settings.

The user must see whether information is:

- live;
- recently synced;
- stale;
- cached;
- incomplete;
- awaiting verification.

## 3. Emergency alerts

Synoptic should support standards and sources used for public warnings.

It should ingest:

- Common Alerting Protocol feeds;
- national and local emergency alerts;
- weather warnings;
- earthquake and tsunami alerts;
- wildfire alerts;
- volcanic activity;
- public-health alerts;
- power and infrastructure alerts;
- transport closures;
- humanitarian coordination notices;
- evacuation notices.

CAP is designed as a general format for all-hazard public warnings and can be delivered over multiple networks. Synoptic should use it where official feeds are available. genui{"refs":["turn154197419search8","turn154197419search11"]}

Every alert should show:

- issuing authority;
- alert type;
- severity;
- urgency;
- certainty;
- affected area;
- effective time;
- expiry time;
- action guidance;
- original alert;
- collection time;
- update history.

Synoptic must not invent evacuation or safety instructions. It may present official instructions, user-created notes, and clearly labelled analysis separately.

## 4. Local map and essential services

The map should work offline where licensing permits.

Useful layers include:

- roads and bridges;
- closures;
- hospitals and clinics;
- shelters;
- pharmacies;
- water points;
- food distribution;
- fuel;
- power facilities;
- communications points;
- schools;
- public buildings;
- checkpoints where publicly and safely documented;
- damaged infrastructure;
- flood and fire zones;
- evacuation areas;
- landmine or danger warnings where verified by an authorised source;
- humanitarian facilities;
- community resources.

Each location should show:

- source;
- last verification;
- operating status;
- opening times;
- accessibility;
- reported capacity where available;
- confidence;
- whether the information is official, humanitarian, community-reported, or inferred.

Maps should avoid exposing sensitive locations that could endanger civilians, shelters, medical staff, or aid workers. Sensitive layers should require explicit user or organisation configuration.

## 5. Community reporting

Users should be able to submit:

- incident reports;
- requests for assistance;
- road closures;
- missing services;
- damaged infrastructure;
- available supplies;
- medical needs;
- shelter capacity;
- missing-person information where appropriate;
- eyewitness observations;
- photos, audio, video, and documents.

Reports should support:

- text;
- voice;
- images;
- video;
- location;
- approximate location;
- time;
- category;
- urgency;
- language;
- anonymous or identified submission;
- follow-up;
- delayed upload;
- low-bandwidth submission.

Community reports must be labelled as reports, not facts, until verified.

## 6. Verification and corroboration

Field conditions create fast-moving rumours and incomplete data.

Synoptic should show:

- number of independent reports;
- source types;
- time consistency;
- location consistency;
- first report;
- official confirmation;
- humanitarian confirmation;
- conflicting reports;
- stale reports;
- user corrections;
- verification status.

Possible statuses:

- unverified;
- reported by one source;
- corroborated;
- officially confirmed;
- disputed;
- outdated;
- resolved;
- false or retracted according to documented evidence.

The system must preserve the underlying reports and explain status changes.

## 7. Humanitarian information

Synoptic should support public humanitarian sources such as:

- ReliefWeb;
- GDACS;
- OCHA feeds and reports;
- humanitarian situation reports;
- public response maps;
- public NGO updates;
- shelter and service directories;
- public logistics notices;
- public health information;
- public displacement information;
- open mapping projects.

ReliefWeb provides programmatic access to humanitarian reports and disaster-related data through an API, subject to its reuse terms. GDACS provides disaster notifications, coordination information, and mapping-related services. genui{"refs":["turn154197419search0","turn154197419search2"]}

Synoptic should preserve source attribution and respect each provider's terms.

## 8. Open mapping and local map improvement

Synoptic should support open mapping workflows:

- import open geospatial data;
- use offline map packages;
- compare map versions;
- accept local corrections;
- record who changed a map layer;
- export mapping tasks;
- link map changes to evidence;
- integrate with humanitarian mapping projects where permitted.

Humanitarian OpenStreetMap work demonstrates the value of rapidly improving roads, buildings, and essential-service mapping in areas where data is incomplete or outdated. genui{"citation":{"ref":"turn154197419search4"}}

## 9. Communications resilience

Field Mode should support multiple communication routes:

- normal internet;
- alternate proxy or relay;
- remote collectors;
- Tor where appropriate;
- SMS gateway;
- email;
- radio or radio-feed metadata;
- mesh or local network integrations;
- delayed synchronisation;
- USB or local file transfer;
- QR-based transfer of small signed data packages.

Any offline or mesh feature should make clear whether data is current, delayed, or locally generated.

## 10. Secure reporting and whistleblowing

Field Mode should connect to the secure whistleblowing system when an organisation enables it.

Use cases include:

- reporting abuses;
- documenting attacks;
- reporting corruption;
- submitting evidence to journalists or NGOs;
- reporting missing services;
- providing confidential humanitarian information.

Secure reports must be isolated from public maps and ordinary dashboards until a trusted recipient deliberately publishes or shares them.

## 11. Live media and local information

Field Mode should allow users to follow:

- official broadcasters;
- local radio;
- emergency radio;
- public service announcements;
- livestreams;
- local community channels;
- humanitarian briefings;
- audio-only feeds;
- caption and transcript sources.

Live media should be presented with source, location, language, programme, status, and last-check information.

When embedding is not permitted, Synoptic should provide an official link.

## 12. Language and accessibility

Field Mode should prioritise:

- local-language interfaces;
- translation;
- original-language display;
- voice input;
- text-to-speech;
- captions;
- large text;
- high contrast;
- simple navigation;
- icon and text combinations;
- screen-reader support;
- right-to-left languages;
- transliteration where useful.

Translations must be marked as translations and must not replace the original alert.

## 13. Personal safety and location handling

Field Mode must give users control over location precision.

Location options:

- exact;
- approximate;
- neighbourhood;
- city;
- region;
- hidden;
- no location.

The system should never automatically publish a user's current location.

A user may create a private check-in or status record, but it should remain private unless explicitly shared.

## 14. Operational coordination

Trusted organisations may use private Field workspaces for:

- needs assessments;
- task assignments;
- supply coordination;
- shelter capacity;
- medical resource tracking;
- volunteer coordination;
- incident updates;
- source review;
- map corrections;
- situation reports.

Coordination workspaces should support roles, assignments, approvals, audit history, and export.

## 15. Field reports and briefings

Synoptic should generate:

- local situation reports;
- incident briefings;
- map-based reports;
- needs summaries;
- service availability reports;
- source and evidence packages;
- change reports;
- morning and evening briefings;
- offline printable reports.

Reports must include:

- collection time;
- data age;
- source list;
- uncertainty;
- gaps;
- affected area;
- open questions;
- actions only when explicitly sourced or user-entered.

## 16. Safety boundaries

Synoptic must not claim:

- that an area is safe;
- that a route is safe;
- that an alert is complete;
- that a community report is verified without evidence;
- that a source is trustworthy solely because it is popular;
- that an absent alert means an absent danger.

The correct language is:

- “No current alert was found from configured sources.”
- “This information was last updated at…”
- “This report is unverified.”
- “Sources disagree.”
- “Coverage is incomplete.”
- “Follow official local instructions where available.”

## 17. Acceptance criteria

Field Mode is useful when a user can:

1. open a low-bandwidth local overview;
2. receive official alerts;
3. see the source and age of every alert;
4. access cached maps and service information offline;
5. submit reports with delayed synchronisation;
6. view community reports separately from verified information;
7. follow local audio, video, radio, and public feeds;
8. use local languages and accessible controls;
9. configure exact or approximate location sharing;
10. use alternate access routes when networks are restricted;
11. create a secure report when necessary;
12. export a current situation package;
13. understand uncertainty and data gaps;
14. continue working when external sources are temporarily unavailable.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 9: FRESHRSS_ASSESSMENT.md

Original path: FRESHRSS_ASSESSMENT.md

BEGIN COMPLETE SOURCE COPY

# FreshRSS Assessment for Synoptic

## Executive conclusion

FreshRSS is a strong reference for the ingestion foundation of Synoptic, but it is not the product we are building.

FreshRSS is a lightweight, self-hosted feed reader. Synoptic is a user-defined intelligence, research, monitoring, evidence, and situational-awareness workspace that can follow anything: feeds, websites, documents, videos, audio, images, APIs, repositories, live sources, local files, and user-provided material.

We should borrow FreshRSS's engineering discipline and mature ingestion patterns without turning Synoptic into an RSS-only application or forking its PHP codebase.

## What FreshRSS demonstrates well

FreshRSS provides a useful reference for:

- Free and self-hosted deployment.
- Low resource consumption and operation on modest hardware.
- SQLite-first installations with other database options for larger deployments.
- Feed discovery, subscription management, grouping, tagging, and reading state.
- RSS and Atom aggregation.
- WebSub-style push updates, reducing unnecessary polling.
- XPath-based scraping when a website does not expose a feed.
- JSON-based source documents.
- OPML import and export.
- Reader APIs for mobile and offline clients.
- CLI administration and automation.
- Extensions instead of hard-coding every integration into the core.
- Multi-user installation and access modes.
- Resharing collected material as HTML, RSS, JSON, or OPML.
- Clear deployment and security documentation.
- A practical small-server and Raspberry Pi mindset.

FreshRSS documents a particularly relevant principle for Synoptic: a useful aggregation system can run on inexpensive hardware, with SQLite and a standard web server, while still supporting a much larger feed collection when required.

## What Synoptic should reuse

### 1. A source onboarding flow

Synoptic should make adding a source as easy as adding a feed in FreshRSS:

1. The user pastes a URL, search phrase, topic, entity, incident, location, channel, repository, or document.
2. Synoptic identifies possible source types.
3. It auto-discovers RSS, Atom, JSON feeds, sitemaps, WebSub endpoints, APIs, video channels, and relevant pages.
4. The user sees the proposed sources before activation.
5. The user can accept all, select individual sources, or edit the source definition.
6. Synoptic begins collecting observations and reports health immediately.

The user should never need to understand the difference between RSS, HTML scraping, APIs, and video metadata to get started.

### 2. A generic generated-feed connector

FreshRSS's XPath approach should become one part of a broader Synoptic page connector.

A generated source definition should support:

- URL and request method.
- CSS or XPath selectors.
- Title, author, timestamp, summary, URL, image, video, audio, and location fields.
- Pagination or sitemap traversal.
- JSONPath extraction for JSON documents.
- Deduplication keys.
- Rate limits and cache duration.
- Change detection.
- Manual preview and test extraction.
- Versioned extraction rules.
- Fallback selectors when a page changes.

This gives Synoptic a useful no-API path for public websites while keeping the result as structured observations rather than pretending every page is an RSS feed.

### 3. Push plus polling

Synoptic should use a source-specific update strategy:

| Source capability | Preferred mode | Fallback |
| --- | --- | --- |
| WebSub or equivalent push | Push subscription | Scheduled polling |
| Official API | API polling with cursors | Backoff and retry |
| RSS or Atom | Conditional polling with ETag/Last-Modified | Normal polling |
| HTML or JSON page | Cached scraping | Exponential backoff |
| Local file or folder | File watcher | Periodic scan |
| User submission | Immediate ingest | Manual review queue |
| Live stream | Metadata polling and authorized embed | Cached channel record |

The scheduler must respect cache headers, conditional requests, per-source limits, exponential backoff, and network conditions. This is important for cheap hosting, metered links, and field use.

### 4. OPML and portable source lists

Synoptic should support OPML import and export for source portability. This makes it possible to start with an existing feed collection, move between installations, and share curated public source bundles.

OPML is only a transport format. It must not limit Synoptic's richer source model. A Synoptic export should also preserve groups, tags, source type, tracking purpose, and optional connector configuration in a companion JSON file.

### 5. Incremental synchronization

FreshRSS's mobile/offline API model is a good starting point for Synoptic.

Synoptic should define a small synchronization API based on:

- Workspace identifier.
- Cursor or since-token.
- Changed observations.
- Read/unread state.
- Saved items.
- Tags and folders.
- Source health changes.
- Conflict-safe updates.
- Delta pagination.
- Local cache expiration.
- Explicit offline queue replay.

The API should be usable by the web UI, future mobile clients, terminal clients, and field deployments without requiring the full dashboard to load.

### 6. Extensions and connector plugins

FreshRSS's extension model should become a first-class Synoptic connector system.

Each connector should declare:

- Source types it handles.
- Required permissions.
- Network destinations.
- Optional API-key requirements.
- Whether it stores media or only metadata.
- Supported update modes.
- Resource cost.
- Authentication requirements.
- Data transformation fields.
- Health and retry behavior.
- Whether it is safe for offline operation.

Examples:

- RSS/Atom connector.
- WebSub connector.
- HTML/XPath connector.
- JSON/JSON-LD connector.
- Sitemap connector.
- YouTube-compatible public metadata connector.
- Podcast/audio connector.
- Git repository connector.
- PDF/document connector.
- Local folder connector.
- Email or webhook connector.
- User-owned proxy/collector connector.

Paid APIs remain optional. Every core workflow must remain useful using public sources, local files, user-supplied keys, and self-hosted connectors.

### 7. Source health as a product feature

FreshRSS treats source management as an operational concern. Synoptic should go further and make source health visible in every workspace.

Track:

- Last successful collection.
- Last attempted collection.
- HTTP status.
- Authentication state.
- Parser status.
- Items collected.
- Duplicate rate.
- Latency and response size.
- Consecutive failures.
- Current backoff.
- Next scheduled update.
- Push subscription state.
- Content-change detection.
- Whether the source is blocked, offline, moved, or malformed.

A source should be recoverable, editable, testable, pausable, and removable from the dashboard.

### 8. Lightweight deployment patterns

FreshRSS reinforces the Synoptic deployment target:

- One-command Docker Compose deployment.
- SQLite by default.
- No paid service required.
- No external database required for the first installation.
- Optional Postgres for larger installations.
- Automatic migrations.
- Health endpoint.
- Backup and restore commands.
- CLI setup and administration.
- Static frontend assets served by the application.
- Clear file-permission and private-data guidance.
- Operation on a low-cost VPS, home server, Raspberry Pi-class computer, or temporary field server.

Synoptic should keep the dependency footprint small. Heavy search, transcription, embeddings, browser automation, and media processing must be optional workers, not requirements for the baseline installation.

### 9. Efficient reader interactions

FreshRSS is also a reference for high-throughput information handling. Synoptic should include:

- Keyboard shortcuts.
- Fast mark-read and save actions.
- Folder and tag navigation.
- Dense and comfortable reading modes.
- Unread and changed-only views.
- Open-original-source action.
- Compact mobile layout.
- Offline cached reading.
- Focus mode for a single topic or investigation.
- Bulk actions.

These should work in Command Center, Research Desk, and Modular World View, not only in a feed-reader screen.

### 10. Resharing and export

Synoptic should let a user export or share a controlled view without forcing everyone to use Synoptic.

Support:

- RSS and Atom views.
- JSON observation feeds.
- HTML briefings.
- OPML source bundles.
- Markdown research packets.
- PDF reports.
- CSV event tables.
- GeoJSON for non-sensitive public observations.
- Read-only workspace views.
- Webhooks and outbound notifications.

Exports must preserve provenance and timestamps. A generated summary must distinguish source facts, extracted claims, user notes, and model-generated interpretation.

## What we should not copy

### RSS as the core data model

An RSS item is not enough for Synoptic. We need an observation model that can represent:

- Text.
- Images.
- Video.
- Audio.
- Documents.
- Maps and coordinates.
- Entities.
- Claims.
- Events.
- Relationships.
- Revisions.
- Source provenance.
- Collection time versus publication time.
- Confidence and corroboration.
- User notes and analyst judgments.

Feeds should be one connector that produces observations.

### The feed-reader information architecture

Synoptic should not become a list of subscriptions with an article column. The dashboard must remain centered on user goals:

- Follow a topic.
- Research a question.
- Track an incident.
- Monitor a place.
- Compare claims.
- Understand what changed.
- Prepare for travel or field work.
- Build a source-backed briefing.
- Maintain a watchlist.

FreshRSS's folders and tags are useful building blocks, but the main navigation should be workspace- and investigation-oriented.

### The PHP stack

FreshRSS's PHP implementation is appropriate for its project and should not be copied into Synoptic. Synoptic already has a lightweight Python backend and Preact frontend. We should borrow the architecture patterns, data-handling discipline, and deployment expectations while keeping the existing stack.

### Treating publication time as collection time

Synoptic must separately store:

- Original publication time.
- Last modified time.
- First observed time.
- Last observed time.
- First corroborated time.
- Local ingestion time.

This is essential for research, breaking events, delayed publication, and offline synchronization.

### Assuming every source is stable

Web pages change, feeds break, live streams move, APIs disappear, and governments or providers may restrict access. Source definitions must be versioned, health-monitored, and replaceable. Users must be able to see why a source stopped producing data.

## Proposed Synoptic ingestion architecture

```
User intent
  -> discovery candidates
  -> source definition
  -> connector selection
  -> fetch / push / local import
  -> normalization
  -> deduplication
  -> observation and evidence records
  -> topic / incident / workspace routing
  -> alerts, research views, exports
```

The important boundary is between a connector and an observation:

- A connector knows how to obtain material.
- A normalizer turns material into a common record.
- An observation keeps the original source and provenance.
- A workspace decides how the observation is displayed and used.
- Optional analysis creates claims, clusters, summaries, timelines, and relationships.

## Recommended data model additions

### Source

- id
- workspace_id
- name
- canonical_url
- source_type
- connector_id
- fetch_mode
- enabled
- configuration
- credentials_reference
- schedule
- last_success_at
- last_attempt_at
- next_attempt_at
- status
- error_count
- last_error
- etag
- last_modified
- bytes_received
- latency_ms

### SourceGroup

- id
- workspace_id
- name
- description
- color
- ordering

### SourceMembership

- source_id
- group_id
- tags

### Observation

- id
- source_id
- external_id
- canonical_url
- observed_at
- published_at
- modified_at
- title
- summary
- content_reference
- media_references
- language
- entities
- locations
- raw_payload_reference
- content_hash
- provenance

### SyncCursor

- client_id
- workspace_id
- cursor
- last_seen_at
- last_acknowledged_at

## Recommended implementation order

### Phase 1 — FreshRSS-inspired ingestion baseline

- Add source CRUD.
- Add source groups and tags.
- Add RSS/Atom parsing with conditional requests.
- Add OPML import/export.
- Add source health records.
- Add incremental observation API.
- Replace dashboard demo data with persisted source/observation data where the backend already supports it.

### Phase 2 — Broader public-source coverage

- Add WebSub subscriptions.
- Add HTML/XPath extraction.
- Add JSON/JSONPath extraction.
- Add sitemap discovery.
- Add generic webpage change detection.
- Add video and audio metadata connectors.
- Add local file and folder ingestion.

### Phase 3 — User intent and discovery

- Paste URL discovery.
- Search/topic/entity/location discovery.
- Candidate source review.
- Automatic source grouping.
- User-defined schedules and alert rules.
- First-run World Now generated from an explicit source policy.

### Phase 4 — Offline and field operation

- Cursor-based sync.
- Service worker cache policy.
- Low-bandwidth mode selected automatically from resource assessment.
- Offline queue for notes and source changes.
- Exportable briefing bundles.
- Local-only workspace option.
- CLI administration and backup/restore.

### Phase 5 — Connector ecosystem

- Connector manifest.
- Permission and destination review.
- Install/enable/disable/update connector controls.
- Connector test harness.
- Resource budget declarations.
- Signed or locally trusted connector packages.
- Documentation and example connector SDK.

## Immediate repository work

The next implementation batch should be:

1. Create the persistent source model and source-health model.
2. Add source CRUD and test endpoints.
3. Add RSS/Atom ingestion with ETag and Last-Modified support.
4. Add OPML import/export.
5. Add source management to the dashboard.
6. Add incremental observation sync.
7. Add tests for malformed feeds, duplicate items, changed feed URLs, backoff, and offline recovery.
8. Keep the existing Preact UI and adaptive resource assessment.
9. Keep all paid providers optional and isolated behind connector configuration.

## Final decision

Use FreshRSS as a reference for:

- Lightweight self-hosting.
- Feed lifecycle management.
- Scraping fallback.
- Push updates.
- Portable source lists.
- Offline synchronization.
- Extensions.
- CLI operations.
- Efficient reading and source health.

Do not fork FreshRSS, do not make RSS the center of Synoptic, and do not replace the current Python/Preact direction. Synoptic should absorb the best ingestion patterns and expand them into a general-purpose, user-configurable observation and research platform.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 10: GODS_EYE_VIEW_INTEGRATION_ROADMAP.md

Original path: GODS_EYE_VIEW_INTEGRATION_ROADMAP.md

BEGIN COMPLETE SOURCE COPY

# God’s Eye View Integration Roadmap

## Purpose

This roadmap records the complete architectural assessment of [God’s Eye View](https://github.com/bilawalsidhu/gods-eye-view) and the capabilities Synoptic should adopt from it.

Synoptic must not become a copy of God’s Eye View. God’s Eye View is a spatial-intelligence visualisation product; Synoptic is a deterministic, free-first information aggregation, investigation, verification, and research platform.

The reusable value is the architecture underneath the interface:

```text
registered sources
      ↓
provider adapters
      ↓
normalized observations
      ↓
evidence, claims, entities, locations, and timelines
      ↓
typed tools
      ↓
research workflows and runs
      ↓
reports, maps, MCP, voice, and optional constrained-model assistance
```

The core path must remain useful without model inference.

## Baseline decision

Adopt these God’s Eye View patterns:

- declarative source/provider manifests;
- normalized source snapshots;
- explicit freshness, coverage, partial, fallback, and unavailable states;
- typed query/action tools;
- one canonical tool catalog with surface projections;
- workflow registry and run lifecycle;
- immutable renderer-neutral artifacts;
- explicit geospatial scopes, geometry, buffers, and routing;
- transport-neutral voice sessions;
- MCP as a catalog adapter;
- provider budgets, timeouts, caching, and typed failures;
- source/license/attribution governance;
- layered deterministic testing and CI.

Do not import these wholesale:

- the Cesium/3D globe stack;
- God’s Eye View’s visual identity or product framing;
- bundled datasets without individual licence review;
- mandatory cloud realtime voice;
- unauthenticated remote/local MCP assumptions;
- provider-specific business logic;
- renderer-specific objects in the research core.

## Required Synoptic architecture

### 1. Source and provider registry

Create a registered source manifest and adapter layer under `app/sources/`.

Each source must declare:

- stable source ID;
- provider and endpoint;
- modality and format;
- language and geographic coverage;
- authentication requirements;
- collection method;
- timeout, byte, item, and concurrency limits;
- freshness and stale-data policy;
- retry and fallback policy;
- caching and retention rules;
- licence, attribution, and redistribution terms;
- privacy and sensitivity classification;
- kill switch;
- review date.

The browser or user must select a registered source ID, never an arbitrary upstream URL.

Recommended modules:

```text
app/sources/
  registry.py
  manifests.py
  contracts.py
  adapters/
  health.py
  licensing.py
  policies.py
```

### 2. Normalized source snapshots

Every connector must return the same envelope:

```json
{
  "source_id": "source-id",
  "retrieved_at": "...",
  "observed_at": "...",
  "status": "nominal|partial|degraded|stale|fallback|unavailable",
  "freshness": "current|stale|unknown",
  "coverage": {},
  "items_received": 0,
  "items_accepted": 0,
  "items_rejected": 0,
  "fallback": false,
  "retry_at": null,
  "errors": [],
  "provenance_id": "..."
}
```

The same snapshot must drive:

- source-health UI;
- search;
- reports;
- voice responses;
- MCP;
- diagnostics;
- model evidence packets.

Provider observation time must remain separate from local retrieval time.

### 3. Observation, evidence, and provenance model

Expand Synoptic beyond the current workspace/source/item foundation.

Add first-class records for:

- raw observations;
- item versions;
- evidence fragments;
- source lineage;
- claims;
- claim support;
- contradictions;
- entities and aliases;
- locations and location mentions;
- relationships;
- timeline events;
- research projects;
- research questions;
- hypotheses;
- annotations;
- reports;
- report sections;
- tool runs;
- workflow runs;
- geospatial observations;
- voice sessions.

Every derived result must link to:

- source and URL/local reference;
- content hash and version;
- publication and retrieval times;
- exact paragraph/page/slide/timestamp/image region/API record;
- transformation history;
- extraction method;
- confidence;
- verification state;
- supporting evidence;
- contradictory evidence;
- whether it is observed, deterministically extracted, model-generated, user-entered, or unresolved.

### 4. Canonical typed tool catalog

Create a single catalog under `app/tools/`.

Tool definitions must include:

- stable name;
- query or action kind;
- description;
- closed input schema;
- required services;
- permission requirements;
- confirmation requirements;
- structured result schema;
- stable error taxonomy;
- cancellation support.

Initial tools:

- `search_sources`;
- `list_sources`;
- `get_source_health`;
- `collect_source`;
- `search_items`;
- `search_entities`;
- `search_locations`;
- `get_evidence`;
- `compare_sources`;
- `compare_claims`;
- `build_timeline`;
- `find_contradictions`;
- `extract_locations`;
- `route_between_points`;
- `calculate_reachability`;
- `trace_provenance`;
- `create_research_run`;
- `get_run_status`;
- `export_report`.

Use typed errors:

```text
invalid_arguments
unauthorized
unavailable
unsupported
malformed
rate_limited
retry_later
stale_data
insufficient_evidence
```

Tools must be dependency-injected and must not contain UI, voice, MCP, or provider-specific presentation logic.

### 5. Tool surfaces

The canonical catalog must project into separate surfaces:

- internal workflow tools;
- REST/API tools;
- voice tools;
- MCP tools;
- CLI tools;
- admin/test tools.

Surface filtering is not authorization. Authorization, workspace scoping, audit logging, rate limiting, and policy enforcement must happen at the catalog boundary and again in the executor.

### 6. Workflow and run manager

Implement the separation:

```text
tool       = one operation
workflow   = product-level research procedure
run        = one execution with lifecycle and provenance
artifact   = serializable presentation output
```

Run states:

```text
queued → running → succeeded
                  ↘ failed
                  ↘ cancelled
```

Each run must preserve:

- immutable input;
- workspace and user;
- origin: UI, API, CLI, voice, MCP, or scheduled job;
- tool calls and parameters;
- source successes and failures;
- retries and fallbacks;
- evidence IDs;
- claims and contradictions;
- geospatial artifacts;
- output and report IDs;
- timestamps;
- cancellation reason;
- reproducibility metadata.

Required guarantees:

- idempotency keys;
- cancellation and abort propagation;
- timeout;
- stale-run protection;
- retry policy;
- progress events;
- audit events;
- renderer-independent artifacts;
- no silent loss of failed sources.

### 7. Geospatial translation and spatial analysis

Location must be a first-class analytical layer, not just a map decoration.

Required pipeline:

```text
unstructured text/media/data
      ↓
location mention extraction
      ↓
geocoding and disambiguation
      ↓
coordinate/geometry confidence
      ↓
time validity and source evidence
      ↓
buffers and affected areas
      ↓
routing and reachability
      ↓
map/report artifact
```

Implement:

- place-name extraction;
- entity/place disambiguation;
- point, line, polygon, corridor, and affected-area geometry;
- administrative hierarchy;
- coordinate confidence;
- alternative candidates;
- source-backed verification;
- temporal validity;
- antimeridian-safe bounds;
- buffer generation;
- route calculation;
- reachable-node analysis;
- nearby hospitals, shelters, water, roads, ports, airports, and infrastructure;
- conflicting location evidence;
- explicit unavailable/estimated states.

Use OSRM, Valhalla, or another open routing graph behind a provider interface. Routing must never convert an unverified location into a falsely precise answer.

Recommended modules:

```text
app/geospatial/
  entities.py
  geocoding.py
  geometry.py
  routing.py
  reachability.py
  provenance.py
```

Every spatial result must contain requested area, actual coverage, resolution, source coverage, confidence, and freshness.

### 8. Voice command and spoken research mode

Voice must be an interface to the same deterministic command and tool layer, never a separate assistant implementation.

Implement a transport-neutral session kernel:

- start;
- stop;
- cancel;
- transcript;
- parse;
- dispatch;
- confirmation;
- progress;
- result;
- error;
- completion.

Default mode:

- push-to-talk;
- visible microphone state;
- visible transcript;
- no always-on listener;
- deterministic command grammar;
- explicit cancellation;
- confirmation for sensitive actions.

Speech recognition is an optional boundary because speech-to-text itself requires a model or service. Supported adapters may include:

- browser/system recognition;
- local `whisper.cpp`;
- optional configured remote provider;
- typed-input fallback.

Voice must work without an LLM after transcription. Commands pass through deterministic matching, validation, and canonical tools.

Sensitive actions require explicit confirmation:

- deletion;
- publication;
- external transmission;
- credential changes;
- private-data sharing;
- paid provider calls;
- source activation with privacy implications.

Original audio is discarded by default. If recording is enabled, retention and deletion must be explicit.

Required voice audit data:

- transcript;
- language;
- recognition provider;
- confidence where available;
- interpreted command;
- confirmation;
- execution result;
- evidence and citations;
- audio retention state.

### 9. Constrained-model boundary

The core platform must work with model inference disabled.

When enabled, a small model may receive only a bounded evidence packet containing:

- user question;
- selected evidence;
- source metadata;
- calculated values;
- known conflicts;
- allowed output schema.

Allowed tasks:

- structured extraction;
- evidence classification;
- claim grouping;
- contradiction explanation;
- cited synthesis;
- unanswered-question identification.

The model must return:

- supporting evidence IDs;
- contradictory evidence IDs;
- uncertainty;
- inference status;
- unanswered questions.

It must not browse unrestricted data, invent sources, execute arbitrary tools, silently remove contradictions, or replace original evidence.

### 10. MCP and API interoperability

Implement MCP in two layers:

```text
portable protocol adapter
      ↓
Synoptic catalog

deployment adapter
      ↓
services, authentication, workspace policy, audit, transport
```

Expose the same canonical tools through:

- REST;
- MCP stdio;
- authenticated MCP HTTP;
- CLI;
- WebSocket/SSE progress events;
- Python client;
- scheduled jobs;
- webhooks.

Remote MCP must require real authentication and workspace authorization. A panel key or local URL is not sufficient access control.

### 11. Security and privacy

Adopt:

- fixed provider registry;
- no arbitrary upstream URLs;
- SSRF protection;
- redirect host validation;
- MIME, byte, timeout, and response-count limits;
- provider-specific budgets;
- server-only secret storage;
- authenticated APIs;
- workspace authorization;
- explicit confirmation;
- audit logs;
- privacy notices;
- external-media consent;
- source-specific data-sharing disclosure;
- secret redaction;
- network-denial tests;
- source kill switches.

Do not rely on same-site checks as authentication. Do not treat process-local rate limits as billing protection. Do not use a development server as a production security boundary.

### 12. Licensing and source governance

Add a machine-readable source/license ledger enforced by CI.

Required fields:

- provider;
- endpoint;
- licence and terms URL;
- attribution;
- redistribution permission;
- derived-data restrictions;
- caching limits;
- credentials;
- commercial/geographic restrictions;
- privacy restrictions;
- kill switch;
- review date.

Code licence, bundled-data licence, runtime-provider terms, media permissions, and user-imported material must remain separate.

### 13. Resource adaptation

Implement device- and workload-aware policy for:

- source polling;
- extraction;
- geocoding;
- routing;
- indexing;
- report generation;
- map rendering;
- optional model calls.

Use:

- lazy loading;
- bounded queues;
- concurrency limits;
- request coalescing;
- byte limits;
- exponential backoff;
- provider cooldowns;
- cache budgets;
- stale-on-error only where permitted;
- hysteresis around expensive resources;
- warm/cold performance measurements;
- source-specific freshness windows.

Do not import God’s Eye View’s heavy Cesium stack. Synoptic should use a lightweight 2D map first and keep geospatial processing independent of rendering.

### 14. Testing and CI

Create separate gates for:

1. pure contract/unit tests;
2. deterministic integration tests;
3. provider fixture tests;
4. security-negative tests;
5. geospatial tests;
6. voice tests using fake speech adapters;
7. frontend/browser tests;
8. optional model-routing tests;
9. deployment and backup tests;
10. licensing and source-policy checks.

Model tests should assert tool selection, argument validity, bounded output, evidence IDs, and refusal behavior—not exact prose.

## Implementation order

### Batch 0 — Baseline reconciliation

- inspect the live Synoptic branch;
- fix current source/item parsing defects;
- add regression coverage;
- document the current schema and API;
- add content hashes, provenance IDs, freshness, and typed source errors;
- verify backend and dashboard together.

### Batch 1 — Source contracts and observations

- source registry;
- manifests;
- connector interface;
- raw observation storage;
- normalized snapshots;
- source health;
- licensing ledger;
- provider limits and retries.

### Batch 2 — Evidence and research model

- evidence fragments;
- item versions;
- claims;
- entities;
- locations;
- timelines;
- contradictions;
- research projects/questions;
- report provenance.

### Batch 3 — Canonical tools

- tool catalog;
- schemas;
- results;
- errors;
- interceptors;
- authorization;
- workspace scoping;
- query tools;
- source/tool audit events.

### Batch 4 — Workflows and runs

- workflow registry;
- run lifecycle;
- cancellation;
- idempotency;
- progress;
- source failure preservation;
- artifacts;
- report generation.

### Batch 5 — Spatial analysis

- geocoding;
- disambiguation;
- geometry;
- buffers;
- OSRM/Valhalla adapter;
- reachability;
- route evidence;
- map artifacts.

### Batch 6 — Voice

- session kernel;
- push-to-talk;
- deterministic grammar;
- speech adapter interface;
- command confirmation;
- cancellation;
- transcript and audit records;
- optional TTS.

### Batch 7 — Constrained model

- bounded evidence packet;
- model adapter;
- schema validation;
- citations;
- conflict preservation;
- model-disabled acceptance tests.

### Batch 8 — MCP, API, and workspace UI

- REST/tool endpoints;
- MCP stdio/HTTP;
- authenticated remote access;
- research desk;
- source-health view;
- evidence/claim/contradiction views;
- timeline and map views;
- voice controls;
- report export.

### Batch 9 — Hardening and release

- security gates;
- licensing gates;
- dependency/secret/container scanning;
- backup/restore drills;
- resource benchmarks;
- accessibility;
- deployment qualification;
- documentation;
- migration and rollback verification.

## Completion criteria

This integration is complete when Synoptic can:

- collect multiple independent sources;
- preserve successful and failed source attempts;
- normalize all observations into a common model;
- trace every claim to exact evidence;
- represent entities, locations, time, and contradictions;
- geocode and route with explicit uncertainty;
- execute research workflows without a model;
- expose the same tools through UI, API, MCP, CLI, and voice;
- use voice with optional speech services and no mandatory LLM;
- give a small model only bounded evidence packets;
- retain source freshness, coverage, fallback, and licensing state;
- run on local hardware with bounded resources;
- operate without paid providers or external AI;
- export a defensible, cited research package;
- pass deterministic, security, provider, geospatial, voice, and deployment tests.


## AlternativeTo six-product expansion

The audit of the exact [God’s Eye View AlternativeTo page](https://alternativeto.net/software/gods-eye-view/) identified six alternatives:

1. World Monitor
2. World Wide View
3. World Monitor GDELT
4. War Monitor
5. World News Pulse
6. Mappit

AlternativeTo is a discovery source, not an authoritative technical source. Product identity, implementation, licensing, and data rights must be verified independently before adoption.

### Comparative decision

| Product | Primary contribution | Model dependence | Synoptic priority |
|---|---|---:|---:|
| World Monitor | Multi-domain source aggregation, APIs, MCP, caching, alerts | Mixed | Critical |
| World Wide View | Plugin-driven geospatial platform and event bus | Low/unclear for core | Very high |
| World Monitor GDELT | GDELT/media-signal mapping | High/unclear | Medium |
| War Monitor | Verification, source families, conflict threads, reconciliation | High | Very high |
| World News Pulse | Lightweight GDELT map, tone, rankings, snapshots | Limited/unclear | Medium |
| Mappit | Place-time corpus, storylines, replay, map layers, MCP | High | Very high |

### World Monitor requirements

Study and implement:

- one canonical service layer behind frontend, REST, MCP, CLI, SDK, voice, and scheduled jobs;
- source-specific manifests, freshness, attribution, fallbacks, and provider limits;
- independent provider loading so one failed source does not suppress the rest;
- cached normalized snapshots;
- source-health and entitlement states;
- cross-domain layers for conflict, aviation, maritime, markets, cyber, disasters, energy, infrastructure, health, and humanitarian data;
- authenticated MCP execution with optional public capability discovery;
- source-aware alerts, cooldowns, delivery records, and webhook verification;
- separate raw observations, deterministic aggregates, derived scores, and model-generated analysis;
- generated or shared API contracts to prevent UI/API schema drift.

Do not copy AGPL-3.0 code or external provider data without a deliberate licence and data-terms review.

### World Wide View requirements

Study and implement:

- source/plugin manifests;
- declared capabilities and permissions;
- a typed internal event bus;
- REST for historical research and SSE/WebSocket for live updates;
- lazy activation of expensive layers;
- renderer-neutral GeoJSON and entity artifacts;
- plugin/source separation from the map renderer;
- controlled Agent Bus commands for focusing maps, evidence, timelines, and layers.

Synoptic plugins must run in controlled workers or isolated processes, use registered host allowlists, declare permissions, expose licence/retention metadata, be revocable, and have resource limits. Do not execute untrusted plugins in the main browser context. Do not copy the Elastic-2.0 core without licence analysis.

### World Monitor GDELT requirements

Treat this as a separate and technically ambiguous product identity, not as the canonical open-source World Monitor repository.

Use the underlying GDELT concept as a registered media-signal provider:

```text
GDELT record
  → media observation
  → location candidate
  → time-window aggregation
  → source-family analysis
  → event hypothesis
```

Every GDELT-derived record must preserve:

- article count;
- distinct publishers;
- source-family count;
- language;
- time window;
- geographic role and precision;
- grid resolution;
- tone and theme;
- media-volume bias;
- verification state;
- original source links.

A media signal must never be treated as a confirmed event without independent evidence.

### War Monitor requirements

Implement the deterministic parts of the documented conflict pipeline:

- event records separate from source articles;
- RSS, Telegram, OSINT, and other connector outputs;
- hashing and exact/fuzzy deduplication;
- source-family grouping;
- event taxonomy;
- location and actor extraction;
- corroboration;
- verification states;
- conflict/research threads;
- reconciliation passes;
- event correction and withdrawal;
- severity components;
- source-linked timelines;
- configurable threshold alerts.

Verification state machine:

```text
unverified
  → single-source
  → corroborated
  → confirmed

confirmed
  → disputed
  → downgraded
  → withdrawn
```

Every transition must preserve the previous state, new state, evidence IDs, source-family count, rule version, timestamp, and automatic/human origin.

Do not use model-generated classification, geolocation, severity, threading, or confirmation as the deterministic authority.

### World News Pulse requirements

Implement a lightweight GDELT media-signal surface:

- scheduled 15-minute or source-configured snapshots;
- headline search;
- deterministic theme filters;
- country and location grouping;
- tone and intensity visualizations;
- reproducible high-impact and unexpected rankings;
- direct original-source links;
- saved query parameters;
- historical snapshots.

Every ranking must expose its formula version, input window, source count, source diversity, and bias caveat. Tone, volume, or “impact” must not be presented as factual event severity.

### Mappit requirements

Adopt the place-and-time research model:

```text
place + time + storyline + evidence
```

Implement:

- durable place records;
- versioned observations and daily snapshots;
- storylines and event threads;
- independent-source counts;
- publisher identity and source-family relationships;
- source-link validation;
- location roles;
- historical map replay;
- typed map layers;
- user pins and collections;
- private/public visibility;
- collaborative comments and moderation;
- route and directions artifacts;
- read-only MCP tools.

A location must preserve its role:

```text
event_location
mentioned_location
actor_location
source_location
route_location
affected_area
```

Mappit.ai’s AI classification, geolocation, clustering, analysis, and assistant features remain optional inspirations, not core requirements. Do not conflate Mappit.ai with the older mappit.net participatory-mapping service.

## New Synoptic data model additions

Add first-class records for:

- `source_families`;
- `publisher_relationships`;
- `observation_versions`;
- `event_records`;
- `event_evidence`;
- `event_links`;
- `verification_transitions`;
- `severity_components`;
- `research_threads`;
- `thread_events`;
- `alert_rules`;
- `alert_instances`;
- `alert_deliveries`;
- `media_signals`;
- `map_layers`;
- `map_artifacts`;
- `map_annotations`;
- `forecast_records`;
- `forecast_probability_history`;
- `forecast_resolutions`;
- `forecast_scores`.

Every event, claim, location, alert, map layer, and forecast must link to source lineage and evidence.

## New deterministic alert lifecycle

```text
candidate
  → active
  → updated
  → stale
  → resolved
  → expired
  → withdrawn
```

Alert rules must support:

- geography and geofences;
- event type;
- source and source family;
- freshness;
- verification state;
- confidence;
- severity components;
- independent-source count;
- escalation delta;
- cooldown;
- acknowledgement;
- delivery history;
- source failure conditions.

## New historical replay requirement

Synoptic must never represent only the current state. It must preserve what was known at each point in time:

- observations available at that time;
- source health at that time;
- verification state at that time;
- evidence supporting the state;
- later corrections and downgrades;
- reports generated from the historical state.

## New plugin and extension security requirements

Any source/plugin extension must declare:

- plugin ID and version;
- publisher;
- permissions;
- registered network hosts;
- licence;
- data retention;
- resource limits;
- signature or explicit trust state;
- sandbox mode;
- revocation state.

Extensions must not receive arbitrary shell, SQL, filesystem, credential, or network access.

## Optional forecasting phase

Forecasting is not part of Synoptic’s inference-free core. After the evidence platform is mature, add an isolated forecasting ledger with:

- explicit forecast questions;
- resolvability criteria;
- probability history;
- evidence snapshots;
- assumptions and counterevidence;
- forecast horizon;
- methodology version;
- resolution;
- Brier score;
- calibration history;
- source/domain reliability.

Observed facts, deterministic indicators, hypotheses, model interpretations, and forecasts must remain separate object types.

## Revised implementation order

1. Baseline reconciliation and current defect fixes.
2. Source registry, manifests, provider limits, licensing, and health.
3. Versioned observations, evidence, publishers, and source families.
4. Deterministic events, deduplication, verification, threads, and reconciliation.
5. Geospatial provenance, location roles, geometry, geofences, and routing.
6. Deterministic alert rules, lifecycle, delivery, and audit.
7. Canonical REST/MCP/CLI/voice tool surfaces.
8. Place-time research UI, historical replay, map artifacts, and collaboration.
9. Optional bounded model adapter.
10. Optional forecast ledger and calibration.
11. Security, licensing, resource, accessibility, backup, and release qualification.

## Final design rule

Synoptic must remain useful with zero inference:

- ingestion;
- aggregation;
- search;
- deduplication;
- source comparison;
- evidence inspection;
- event verification;
- timelines;
- maps;
- routing;
- alerts;
- reports;
- MCP;
- voice commands.

Models may enrich, translate, summarize, propose clusters, or generate optional forecasts, but they must never be the foundation, authority, security boundary, or source of truth.


## Forecasting is a first-class Synoptic subsystem

Forecasting is not merely an optional future add-on. Synoptic must be able to estimate the likelihood of future incidents, conflicts, disruptions, hazards, and other user-defined outcomes from historical and live evidence.

The core distinction is:

~~~text
observed facts
      ↓
deterministic indicators
      ↓
forecast features
      ↓
forecast model or rule
      ↓
probability with horizon
      ↓
later outcome resolution
      ↓
calibration and scoring
~~~

Synoptic must never present a forecast as a fact, prediction certainty, or operational guarantee.

### Forecast types

Support forecasts for:

- incident occurrence;
- conflict escalation;
- conflict spread;
- infrastructure failure;
- route or access disruption;
- humanitarian deterioration;
- protest or unrest activity;
- cyber incident recurrence;
- disaster impact;
- supply or transport disruption;
- source or signal anomalies;
- user-defined measurable outcomes.

Each forecast must define:

- a precise question;
- geographic scope;
- event/outcome definition;
- forecast horizon;
- probability;
- baseline;
- evidence snapshot;
- indicators used;
- assumptions;
- counterevidence;
- uncertainty;
- methodology version;
- publication time;
- resolution criteria;
- resolution time;
- outcome;
- calibration score.

Example:

~~~json
{
  "question": "Will a road closure be reported within this corridor during the next 72 hours?",
  "scope": {
    "geometry": {},
    "location_id": "loc-123"
  },
  "horizon": {
    "start": "...",
    "end": "..."
  },
  "probability": 0.63,
  "baseline_probability": 0.18,
  "evidence_ids": ["ev-1", "ev-2"],
  "indicators": [
    "increasing incident velocity",
    "weather deterioration",
    "two independent disruption reports"
  ],
  "counterevidence": [],
  "methodology": "deterministic-risk-v1",
  "status": "open"
}
~~~

### Deterministic forecasting core

The inference-free forecasting path must use explainable features such as:

- historical event frequency;
- recurrence intervals;
- event velocity;
- escalation or de-escalation trend;
- geographic spread;
- proximity to infrastructure;
- source-family diversity;
- corroboration;
- freshness;
- seasonality;
- change points;
- persistence;
- missing-data penalties;
- related historical episodes;
- known leading indicators;
- baseline rates.

The deterministic engine may use:

- moving averages;
- exponentially weighted rates;
- survival/hazard estimates;
- Bayesian updating with explicit priors;
- change-point detection;
- logistic or count models;
- state-transition models;
- calibrated rule scores;
- historical analogues.

Every forecast must expose which method produced it and how each indicator affected the result.

### Optional model-assisted forecasting

A small model may propose:

- additional indicators;
- alternative hypotheses;
- event relationships;
- candidate forecasts;
- counterarguments;
- narrative explanations.

It may not silently publish a forecast. Model-assisted forecasts must pass deterministic validation and be stored with:

- model/provider;
- model version;
- prompt or input-packet version;
- evidence IDs;
- output schema;
- uncertainty;
- validation result;
- human approval state where required.

### Forecast updates

Forecasts must be versioned rather than overwritten:

~~~text
0.31 → 0.44 → 0.67 → 0.52 → resolved
~~~

Every update records:

- previous probability;
- new probability;
- delta;
- new evidence;
- changed assumptions;
- source failures;
- update reason;
- timestamp;
- responsible workflow;
- model or rule version.

### Forecast resolution and scoring

A forecast cannot be evaluated until its outcome definition is resolved.

For binary outcomes, Synoptic should calculate the Brier score:

~~~text
Brier score = (probability - outcome)^2
~~~

The system should provide:

- calibration curves;
- reliability diagrams;
- Brier scores;
- resolution and sharpness;
- performance by domain;
- performance by geographic region;
- performance by forecast horizon;
- performance by source set;
- performance by methodology version;
- comparison of deterministic and model-assisted methods.

Accuracy must not be evaluated only by whether an event happened. A forecast that assigns 0.51 to everything is different from a calibrated forecast that distinguishes high and low risk.

### Forecast safety and presentation

The UI must clearly separate:

- observed evidence;
- deterministic indicators;
- hypotheses;
- forecast probability;
- model interpretation;
- resolved outcome.

Every forecast view must show:

- probability;
- horizon;
- scope;
- confidence/uncertainty;
- baseline;
- evidence;
- counterevidence;
- method;
- last update;
- missing data;
- resolution status;
- calibration history where available.

Use language such as:

- “estimated likelihood”;
- “based on available evidence”;
- “uncertainty is high because…”;
- “not a confirmed event”;
- “data coverage is incomplete”.

Do not use:

- “will happen”;
- “guaranteed”;
- “confirmed future event”;
- a single unexplained risk number.

### Forecasting roadmap placement

Forecasting becomes a core vertical after the evidence/event foundation:

1. versioned observations and provenance;
2. event/evidence/entity/location model;
3. source independence and verification;
4. deterministic indicators and alerting;
5. forecast objects, horizons, updates, and resolution;
6. historical backtesting and calibration;
7. optional model-assisted forecasts;
8. forecasting dashboards, reports, and MCP tools.

Forecasting must remain separate from operational decision authority. Synoptic provides evidence-backed estimates and transparent uncertainty; users remain responsible for decisions.


## Complete capability-inventory expansion

The shared capability assessment establishes that Synoptic is not merely a monitoring, conflict, map, or forecasting application. It is a local-first, free-first, general-purpose information, research, field-coordination, incident, and evidence system.

Its five workflow modes are first-class:

| Mode | Purpose |
|---|---|
| Follow | Continuous monitoring, rules, alerts, snapshots, and explainability |
| Research | Questions, hypotheses, claims, evidence, comparisons, and cited reports |
| Incident | Chronology, status history, conflicting accounts, and situation reports |
| Field | Offline assignments, check-ins, voice, low bandwidth, and queued synchronisation |
| Idea | Concepts, assumptions, arguments, revision tracking, and conversion into research or follows |

All modes share the same workspaces, sources, observations, evidence, entities, locations, timelines, claims, tasks, alerts, reports, and provenance.

### Complete source coverage

The source architecture must support:

- RSS, Atom, websites, sitemaps, JSON, CAP, tables, and public APIs;
- video, audio, captions, transcripts, keyframes, OCR, and timestamped evidence;
- PDFs, Office files, archives, spreadsheets, and fine-grained document locators;
- images, OCR regions, metadata, and image provenance;
- GitHub, GitLab, Gitea, Forgejo, commits, issues, and repositories;
- social and federated sources;
- scientific, government, health, hazard, humanitarian, and open-data sources;
- webhooks and live streams;
- local files, notes, and imported workspace material.

Automatic source discovery must parse the user’s intent, search registries/catalogues, rank sources by relevance, diversity, health, cost, licence, and coverage, and propose a source set before collection.

### Complete shared data model

The roadmap must include these core records:

~~~text
Source
Connector
FetchJob
RawObservation
ObservationVersion
NormalisedItem
EvidenceFragment
Publisher
SourceFamily
Entity
Location
Event
Claim
Hypothesis
Relationship
TimelineEvent
ResearchProject
ResearchQuestion
Incident
FieldAssignment
Idea
Forecast
Alert
Task
Report
MapLayer
MapArtifact
AuditEvent
~~~

Every result must preserve:

- original source and URL/local reference;
- exact page, paragraph, character, byte, sheet, row, timestamp, frame, or image-region locator;
- publication, observation, and collection timestamps;
- content hash and version;
- source-family and syndication lineage;
- extraction and transformation history;
- geographic interpretation;
- evidence status;
- contradictions;
- model/provider metadata;
- user annotations;
- corrections and supersession.

### Evidence and provenance risk

The evidence-locator and provenance system is a top-level architecture risk. It must be implemented before reports, forecasts, maps, and model features are built.

No report, alert, map, forecast, or conclusion may exist without a traceable path back to the exact observations used to create it.

### Multi-domain research

Synoptic must combine, where enabled:

- news and public reporting;
- conflict and protest signals;
- cyber and technical intelligence;
- infrastructure;
- aviation and maritime;
- weather and disasters;
- health and disease;
- humanitarian displacement;
- energy and markets;
- transport and logistics;
- public records;
- field submissions;
- repositories and technical sources.

Each domain publishes into the same normalized observation, evidence, event, and provenance model. Independent sources must be collected independently; source success, staleness, partial coverage, and failure must all be preserved.

## Operational and humanitarian capability

Synoptic must support public-interest situational awareness without becoming a tactical targeting, weapons, intrusion, or covert surveillance system.

### Field mode

Field mode requires:

- offline assignments;
- durable local queues;
- resumable and conflict-aware synchronisation;
- check-ins;
- low-bandwidth updates;
- multilingual and high-contrast interfaces;
- voice entry;
- local evidence capture;
- image/audio/document attachments;
- location and time metadata;
- read-only emergency mode;
- honest capability degradation.

### Humanitarian and disaster coordination

Add:

- affected-population records;
- evacuation flows;
- shelter and site profiles;
- resource and relief inventories;
- service monitoring;
- distribution tracking;
- field validation;
- partner coordination;
- disaster and hazard layers;
- route/access disruption;
- humanitarian situation reports;
- change alerts;
- offline field packs.

Synoptic should learn from systems such as Zite Manager, OCHA coordination dashboards, Qlik relief views, IFRC situational-awareness work, and emergency-management platforms, while remaining general-purpose and inspectable.

### Secure tip-line mode

Secure submissions must be an isolated service boundary supporting:

- anonymous, confidential, and identified submission modes;
- encryption;
- minimal metadata;
- separate reviewer access;
- submission integrity;
- retention and deletion policies;
- isolated storage;
- multilingual intake;
- controlled evidence transfer into a research workspace;
- explicit identity separation;
- audit without exposing whistleblower identity.

Tip-line data must not be treated as an ordinary public source or exposed through normal workspace search without authorization.

## Interoperability and competitive lessons

### Local OSINT investigation

Study Azimut-style capabilities:

- folder-based cases;
- timelines;
- graph views;
- SHA-256 media integrity;
- geolocation proof;
- report export;
- local/manual investigation.

Synoptic must add automatic monitoring, multi-source collection, Follow, Incident, Field, Idea, and Forecast modes.

### Deterministic change monitoring

Study UnlimitedPipe-style capabilities:

- composable source pipelines;
- field-level change detection;
- local execution;
- machine-readable output;
- event-level provenance;
- no-account operation.

Expose these capabilities through Synoptic’s CLI, API, and workflow engine.

### Intelligence analysis

Study Kaseware-style capabilities:

- case management;
- link analysis;
- geospatial search;
- evidence management;
- on-premises and air-gapped deployment.

Synoptic must remain free-first, general-purpose, and user-controlled.

### Threat intelligence

Support interoperability with MISP and OpenCTI where useful:

- structured indicators;
- observables;
- STIX/TAXII-compatible exchange where appropriate;
- confidence;
- marking definitions;
- source references;
- relationships;
- sharing restrictions.

Threat intelligence remains one domain inside Synoptic, not the entire product identity.

### Whistleblowing

Study GlobaLeaks-style boundaries for anonymous submissions, encryption, multilingual intake, reviewer separation, and retention control.

### Common operational picture patterns

Study high-level defensive patterns from TAK, NATO OMNI, MAINSAIL/SINBAD, Fortion-style intelligence systems, and emergency-response networks:

- shared map state;
- multi-source fusion;
- secure collaboration;
- identity and permission boundaries;
- edge/offline operation;
- resilient synchronization;
- source freshness;
- common operational picture concepts.

Explicit exclusions:

- weapons targeting;
- tactical engagement;
- offensive military workflows;
- intrusion operations;
- covert surveillance;
- autonomous operational decisions.

## Revised platform architecture

~~~text
registered sources
      ↓
source discovery and policy
      ↓
raw observations
      ↓
versioned evidence
      ↓
entities, locations, events, and relationships
      ↓
source-family grouping and verification
      ↓
shared workflow layer
      ├─ Follow
      ├─ Research
      ├─ Incident
      ├─ Field
      ├─ Idea
      └─ Forecast
      ↓
maps, alerts, reports, API, MCP, CLI, voice, and offline clients
      ↓
optional bounded model assistance
~~~

The model remains downstream of evidence. It cannot be the source of truth, security boundary, authority for verification, or requirement for basic operation.

## Three critical engineering risks

### 1. Provenance complexity

Every observation, claim, map, alert, forecast, and report must be traceable to exact source material.

### 2. Free-first guarantee

The platform must be continuously tested with:

- paid providers disabled;
- remote models disabled;
- major sources unavailable;
- slow or intermittent networks;
- offline mode;
- local files only;
- limited memory and CPU.

### 3. Interaction integrity

Every visible control, dashboard panel, voice command, alert, and workflow action must connect to a real service and expose honest:

- empty;
- loading;
- stale;
- partial;
- failed;
- unavailable;
- degraded;
- successful

states.

The product must not use attractive mock controls to hide incomplete functionality.

## Revised implementation order

1. Provenance and evidence locators.
2. Source registry, discovery, connector contracts, licensing, health, and resilient ingestion.
3. Versioned observations, publishers, source families, and raw payload storage.
4. Entities, locations, events, claims, relationships, and timelines.
5. Deduplication, source independence, verification, contradictions, and reconciliation.
6. Follow, Research, Incident, Field, and Idea workflow foundations.
7. Geospatial layers, route awareness, geofences, and historical replay.
8. Deterministic alerts, automation, and delivery audit.
9. Offline/field synchronization and low-bandwidth operation.
10. Secure tip-line isolation and controlled evidence transfer.
11. Interoperability with MISP/OpenCTI and public-interest data systems.
12. Forecast objects, deterministic indicators, backtesting, and calibration.
13. REST, MCP, CLI, voice, collaboration, and deployment profiles.
14. Optional constrained model layer.
15. Security, licensing, accessibility, backup, recovery, resource, and release qualification.

## Completion definition for the expanded platform

Synoptic is complete when a user can:

- define any subject, location, incident, question, idea, or forecast;
- discover and combine diverse global sources;
- collect text, media, documents, APIs, repositories, field submissions, and live streams;
- inspect the exact evidence behind every result;
- distinguish independent corroboration from syndicated repetition;
- track entities, locations, events, claims, contradictions, and timelines;
- monitor a subject continuously;
- conduct a structured research project;
- manage an incident;
- operate in the field while offline;
- coordinate humanitarian information and resources;
- submit or receive protected tips;
- create geospatial views and route-aware analysis;
- issue deterministic alerts;
- generate and calibrate forecasts;
- work through REST, CLI, MCP, voice, and the web interface;
- export and restore the complete workspace;
- operate without paid providers, hosted control planes, or remote models.

Synoptic must remain a public-interest research and coordination platform, not a tactical targeting system, not an intrusion framework, not a black-box AI engine, and not a safety guarantee.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 11: HUMANITARIAN_MOVEMENT_SAFETY.md

Original path: HUMANITARIAN_MOVEMENT_SAFETY.md

BEGIN COMPLETE SOURCE COPY

# Humanitarian Movement Safety

Synoptic should support humanitarian teams, aid organisations, journalists, medical workers, and civilian convoy operators travelling through unstable, disaster-affected, or conflict-affected areas.

The purpose is to help people understand changing conditions and make safer movement decisions from public, authorised, and user-provided information.

It is not a guarantee of safety and it is not a tactical combat system.

## 1. Movement profile

A user should be able to create a movement plan containing:

- origin;
- destination;
- planned route;
- alternate destinations;
- vehicle type;
- convoy size;
- departure time;
- expected arrival time;
- cargo category;
- medical or humanitarian mission;
- operating constraints;
- communication capabilities;
- fuel range;
- medical capability;
- accessibility requirements;
- permitted roads or crossings;
- areas to avoid;
- emergency contacts;
- team members;
- check-in schedule.

Sensitive details should remain private to the authorised workspace.

## 2. Route awareness

For a planned route, Synoptic should display:

- roadblocks;
- checkpoints where publicly documented;
- border and crossing status;
- road closures;
- damaged roads and bridges;
- flooded or blocked routes;
- reported conflict incidents;
- recent explosions or attacks;
- public reports of armed presence;
- militia or faction activity reported near the area;
- official advisories;
- humanitarian access restrictions;
- weather and natural hazards;
- hospitals and clinics;
- shelters and aid facilities;
- fuel, water, and communications;
- alternate routes;
- source age;
- source confidence;
- contradictory reports;
- information gaps.

The system must distinguish between:

- official information;
- humanitarian organisation reporting;
- verified public reporting;
- community reports;
- user reports;
- historical information;
- model-generated inference.

## 3. Movement-risk brief

Before departure, Synoptic should produce a movement-risk brief.

It should contain:

- route overview;
- latest known conditions;
- reported hazards;
- recent incidents near the route;
- known closures and access restrictions;
- service availability;
- communication coverage;
- weather;
- alternate routes;
- source list;
- confidence and uncertainty;
- data freshness;
- unresolved questions;
- emergency contacts;
- recommended verification steps.

The brief must use clear language such as:

- “Three recent public reports are associated with this route.”
- “This road closure was last confirmed two hours ago.”
- “Reports regarding the northern crossing conflict.”
- “No current information was found for this segment.”
- “Communications coverage is unknown beyond this point.”

It must never say that a route is guaranteed safe.

## 4. Public armed-presence information

Synoptic may display public, time-stamped, coarse-grained reports of:

- armed checkpoints;
- reported patrol activity;
- public faction presence;
- armed clashes;
- reported territorial changes;
- threats against aid workers;
- public security advisories;
- humanitarian access restrictions.

These reports must show:

- source;
- publication time;
- event time;
- geographic precision;
- collection time;
- confidence;
- corroboration;
- whether the information is historical or current;
- whether the source is independent or syndicated.

The platform must not provide live tactical tracking, targeting, engagement advice, or combat-route optimisation.

## 5. Risk layers

A route view should support separate layers for:

- armed conflict;
- civil unrest;
- crime;
- roadblocks and checkpoints;
- unexploded ordnance and mine warnings;
- abduction or kidnapping warnings;
- natural hazards;
- weather;
- fire;
- flood;
- disease;
- infrastructure failure;
- power;
- water;
- communications;
- medical access;
- humanitarian access;
- border and customs status;
- fuel and supply availability.

Users should be able to enable and disable layers.

Every layer should have a legend, source list, last update, and confidence indicator.

## 6. Route alternatives

Synoptic may generate route alternatives based on:

- public road closures;
- official advisories;
- mapped hazards;
- vehicle constraints;
- bridge and road condition;
- fuel range;
- medical access;
- border status;
- weather;
- communications;
- humanitarian access.

Alternatives must be labelled as information-based options, not safe-route guarantees.

The user must be able to see why a route was recommended or excluded.

The system must never optimise routes for attack, evasion, pursuit, interception, or combat operations.

## 7. Check-ins and convoy status

A movement workspace should support scheduled check-ins.

A team can configure:

- departure confirmation;
- checkpoint confirmation;
- arrival confirmation;
- timed check-ins;
- missed-check-in escalation;
- emergency contact notification;
- status messages;
- location precision;
- offline queueing;
- delayed synchronisation.

Check-ins should support:

- exact location;
- approximate location;
- named place;
- route segment;
- no location;
- text;
- voice;
- photo;
- incident note.

The user controls how much location information is shared and with whom.

## 8. Communications awareness

The movement workspace should track:

- mobile coverage;
- radio coverage;
- satellite communications where configured;
- internet availability;
- known outages;
- power availability;
- charging points;
- public communication centres;
- fallback communication options.

The user should be able to download an offline communications card containing:

- emergency numbers;
- local contacts;
- radio channels where appropriate and authorised;
- medical contacts;
- embassy or consular contacts;
- organisation contacts;
- fallback instructions;
- last known connectivity information.

## 9. Offline route packs

Before departure, users should be able to create an encrypted offline package containing:

- map tiles where licensed;
- route;
- alternate routes;
- road conditions;
- source snapshots;
- official advisories;
- service locations;
- emergency contacts;
- check-in schedule;
- local-language instructions;
- cached reports;
- last update time;
- data-age warnings.

The package should remain useful without network access and should synchronise new information when connectivity returns.

## 10. Low-bandwidth operation

The movement interface must work on unreliable connections.

Required features:

- text-first mode;
- compressed maps;
- optional image and video loading;
- small alert payloads;
- queued check-ins;
- resumable downloads;
- SMS or email gateway where configured;
- local cache;
- delayed upload;
- battery-saving mode;
- Wi-Fi-only media;
- manual refresh;
- explicit sync status.

## 11. Route-change alerts

Users may configure alerts for:

- new incident near the route;
- reported roadblock;
- checkpoint status change;
- crossing closure;
- new official warning;
- hospital or shelter closure;
- communications outage;
- weather threat;
- flood or fire;
- new public report of armed activity;
- contradiction between sources;
- information becoming stale;
- missed convoy check-in.

Every alert should include:

- what changed;
- location;
- time;
- source;
- confidence;
- route segment affected;
- original evidence;
- recommended verification action;
- whether an alternative route exists.

## 12. Community and field reports

Users in the area may submit:

- road conditions;
- roadblocks;
- damaged infrastructure;
- service availability;
- security incidents;
- medical needs;
- shelter capacity;
- supply availability;
- communications status;
- eyewitness observations;
- images;
- video;
- audio;
- documents.

Reports must be labelled as:

- unverified;
- reported by one source;
- corroborated;
- officially confirmed;
- disputed;
- outdated;
- resolved;
- retracted.

A report must not become an official warning automatically.

## 13. Verification

Synoptic should compare route information against:

- official advisories;
- humanitarian organisations;
- local public reporting;
- multiple independent sources;
- mapping data;
- weather and hazard feeds;
- user reports;
- historical conditions;
- source updates.

It should detect when multiple reports are copied from the same origin.

It should show:

- independent source count;
- source types;
- time consistency;
- geographic consistency;
- contradictions;
- first report;
- latest confirmation;
- stale data;
- missing coverage.

## 14. Team coordination

Authorised organisations may use a private movement workspace with:

- role-based access;
- team roster;
- route ownership;
- movement approval;
- check-in monitoring;
- incident logging;
- emergency escalation;
- secure notes;
- task assignments;
- audit history;
- exportable movement record.

Suggested roles:

- movement coordinator;
- team leader;
- driver;
- medical lead;
- security adviser;
- dispatcher;
- reviewer;
- observer.

The system should not expose team movement data publicly.

## 15. Incident logging during movement

A team member should be able to record:

- time;
- route segment;
- approximate location;
- incident type;
- description;
- media;
- affected people;
- road status;
- service status;
- immediate needs;
- follow-up action;
- confidence.

The record should work offline and sync later.

After the movement, the team can generate:

- incident timeline;
- route history;
- source and evidence package;
- lessons learned;
- road condition report;
- humanitarian access report;
- follow-up tasks.

## 16. Language and accessibility

Movement safety should support:

- local-language alerts;
- original-language display;
- translation;
- voice input;
- text-to-speech;
- captions;
- large text;
- high contrast;
- simple controls;
- screen readers;
- offline language packs;
- icons paired with text.

Translated alerts must retain the original alert.

## 17. Private and secure operation

Movement workspaces should support:

- encryption;
- MFA;
- hardware keys;
- scoped access;
- revocable sessions;
- device management;
- encrypted local cache;
- secure exports;
- remote cache deletion where available;
- no third-party analytics;
- configurable location precision;
- explicit sharing controls.

The platform must show users when location, route, or check-in data is being shared.

## 18. Safety boundaries

Synoptic may provide public-source situational awareness and humanitarian movement support.

It must not provide:

- target selection;
- strike planning;
- combat movement;
- engagement recommendations;
- real-time tactical unit tracking;
- weapon employment;
- interception planning;
- assistance evading detection during combat;
- unauthorised restricted-source access.

## 19. Completion criteria

Humanitarian Movement Safety is complete when a user can:

1. define a movement plan;
2. load the route and destination;
3. see current public information around the route;
4. identify reported roadblocks and closures;
5. see recent conflict and hazard reports;
6. inspect public reports of armed presence with timestamps and confidence;
7. compare alternate routes;
8. find hospitals, shelters, aid, fuel, water, and communications;
9. download an encrypted offline route pack;
10. receive low-bandwidth route-change alerts;
11. submit delayed field reports;
12. use scheduled check-ins;
13. coordinate privately with an authorised team;
14. generate a post-movement evidence and incident report;
15. understand exactly what is known, stale, uncertain, or missing.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 12: LAPTOP_TESTING.md

Original path: LAPTOP_TESTING.md

BEGIN COMPLETE SOURCE COPY

# Synoptic laptop test build

This is the current source-run test version. It requires Python 3.11+ and Node.js/npm for the frontend build. No paid API keys are required for the default workspace.

## Linux/macOS

```bash
git clone https://github.com/andreipath26/Synoptic.git
cd Synoptic
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[test]"
cd frontend
npm ci
npm run build
cd ..
SYNOPTIC_AUTO_INGEST=1 SYNOPTIC_SCHEDULER_ENABLED=1 uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/` for the dashboard and `http://127.0.0.1:8000/docs` for the API.

## Windows PowerShell

```powershell
git clone https://github.com/andreipath26/Synoptic.git
cd Synoptic
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
cd frontend
npm ci
npm run build
cd ..
$env:SYNOPTIC_AUTO_INGEST = "1"
$env:SYNOPTIC_SCHEDULER_ENABLED = "1"
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## Verify before testing

```bash
pytest
```

The application stores its SQLite database in `synoptic.db` by default. To keep it elsewhere, set `SYNOPTIC_DATABASE` to an explicit path.

This is a development/test build, not yet a signed desktop installer. The default World Now workspace includes free public sources and records source failures individually; paid providers are not required.

END COMPLETE SOURCE COPY

---

## Consolidated source document 13: LIVE_STREAMING.md

Original path: LIVE_STREAMING.md

BEGIN COMPLETE SOURCE COPY

# Live Source and Streaming Model

Al Jazeera is an example of a live broadcaster, not a Synoptic-specific dependency.

Synoptic should support live sources from any provider when the stream is publicly accessible or the user has authorised access.

## Supported live-source types

- official broadcaster live pages;
- official embedded players;
- HLS streams;
- MPEG-DASH streams;
- WebRTC streams;
- RTMP or SRT sources where a compatible server-side gateway is configured;
- YouTube Live;
- Twitch;
- public community streams;
- public radio streams;
- podcasts and live audio;
- webcams;
- user-owned cameras;
- user-provided authenticated streams;
- local network streams;
- event livestreams;
- government and public-service streams.

## Generic live-source configuration

A live source should contain:

- provider name;
- channel or stream name;
- official page URL;
- player or embed URL;
- direct manifest URL when permitted;
- protocol;
- modality;
- language;
- region availability;
- authentication method;
- DRM requirement;
- captions;
- programme schedule or EPG;
- thumbnail;
- current status;
- fallback sources;
- user notes;
- terms and access notes.

## Playback strategy

Synoptic should use the least invasive supported method:

1. authorised official embed;
2. official player page;
3. browser playback of a permitted HLS/DASH/WebRTC stream;
4. authenticated user-provided stream;
5. external-link fallback when embedding or playback is unavailable.

Synoptic must not automatically copy, record, proxy, restream, scrape, or redistribute third-party broadcasts.

A live source that is geo-blocked, DRM-protected, login-protected, or not authorised for embedding should open through the provider's official page or be marked unavailable. Users may provide their own credentials or stream URL where they have the right to do so.

## Live-source registry

The platform should maintain a connector registry rather than hard-coding one broadcaster.

Examples of registry entries:

- international news broadcaster;
- national public broadcaster;
- regional broadcaster;
- financial news channel;
- technology event stream;
- scientific conference;
- sports or cultural event;
- emergency/public-service channel;
- local webcam;
- community stream;
- radio station;
- user-owned camera.

The user can add a provider by:

- selecting a known provider;
- pasting an official live page;
- pasting an authorised stream URL;
- importing a playlist or channel;
- adding credentials;
- creating a custom connector.

## Dashboard behavior

The live panel should support:

- multiple simultaneous live sources;
- one primary source;
- source switching;
- picture-in-picture;
- audio-only mode;
- captions;
- schedule;
- current programme;
- next programme;
- stream health;
- region/access status;
- source provenance;
- open official page;
- user enable/disable;
- fallback source selection.

The user may create a live-source group such as:

- World News;
- Local News;
- Financial Markets;
- Technology;
- Science;
- Emergency Services;
- Sports;
- Custom.

## Live stream and monitoring relationship

A live stream is not only a video tile.

When permitted, Synoptic can separately collect:

- programme metadata;
- captions;
- transcripts;
- timestamped events;
- links from the official page;
- related articles;
- schedule changes;
- stream availability;
- user-created notes.

The stream remains the live source. Derived transcripts, events, and notes become searchable observations linked to timestamps.

## Free-first operation

The live-source layer must work without paid data providers when users supply public official streams or public live pages.

Paid services may be added for:

- commercial stream directories;
- premium channels;
- authenticated enterprise streams;
- hosted transcription;
- translation;
- caption generation;
- archive access;
- media intelligence.

Paid services must remain optional.

## Important limitation

“Any live source” means Synoptic should have a generic mechanism for any compatible, accessible, and authorised source. It cannot guarantee playback for a stream that is:

- not publicly accessible;
- geo-restricted;
- DRM-protected without a supported licence;
- blocked by the provider;
- available only inside a proprietary application;
- prohibited from embedding or automated access.

In those cases Synoptic should show the source, explain the limitation, and provide the official fallback link.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 14: NON_CENSORSHIP_AND_USER_CONTROL.md

Original path: NON_CENSORSHIP_AND_USER_CONTROL.md

BEGIN COMPLETE SOURCE COPY

# Non-Censorship and User-Control Policy

## Core principle

Synoptic must not decide what a user is allowed to research based on political opinion, controversy, ideology, country, religion, institution, or subject matter.

The user defines the research scope.

If a user wants to follow or research a field, person, organisation, incident, movement, technology, conflict, theory, public controversy, or obscure subject, Synoptic should support that request.

## What Synoptic must not do

Synoptic must not:

- maintain hidden political blacklists;
- suppress sources because they are controversial;
- force a preferred narrative;
- remove a source solely because it is unpopular;
- hide inconvenient claims;
- silently downgrade a source because of ideology;
- decide that a topic is too sensitive for research;
- prevent searches based only on subject matter;
- delete collected evidence because it is uncomfortable;
- label disputed information as false without showing the evidence;
- pretend that unavailable information was never requested;
- silently replace a source with a different source.

## User control

The user controls:

- topics;
- sources;
- keywords;
- exclusions;
- languages;
- geographic scope;
- modalities;
- ranking preferences;
- source weighting;
- alerts;
- retention;
- dashboard layout;
- research visibility;
- AI providers;
- local versus external processing;
- whether to use automatic source discovery;
- whether to accept discovered sources.

Any automatic filter must be visible, editable, and disableable.

## Neutral collection

Synoptic should collect and present:

- official sources;
- independent sources;
- local sources;
- specialist sources;
- opposing viewpoints;
- primary documents;
- secondary analysis;
- public criticism;
- minority perspectives;
- disputed claims;
- corrections;
- source disagreement.

The system should show provenance and evidence rather than deciding what the user is permitted to see.

## Ranking transparency

Ranking may use relevance, recency, source diversity, corroboration, user preferences, and event activity.

The ranking explanation must be visible.

Users should be able to:

- sort chronologically;
- view all matching results;
- disable relevance ranking;
- change source weights;
- inspect excluded results;
- turn off deduplication;
- expand clustered items;
- view low-confidence and contradictory results;
- export the complete result set.

No source should be hidden solely because a model considers it unreliable. The system can display reliability indicators and evidence quality, but the user decides how to interpret them.

## Availability transparency

If information cannot be collected, Synoptic must explain why:

- source unavailable;
- network blocked;
- region restricted;
- authentication required;
- paywall;
- provider API limit;
- robots or terms restriction;
- connector failure;
- content removed;
- source not found;
- user has not enabled the required route.

The system should offer alternatives where available, but must never hide the failure.

## Security is not editorial censorship

Synoptic may still protect the application from technical threats such as:

- malware uploaded as a file;
- stolen credentials;
- database compromise;
- unauthorised access;
- malicious code execution;
- secret leakage;
- destructive automation;
- denial of service.

These are controls on how the software operates, not restrictions on what the user may research.

The platform should not turn technical safeguards into viewpoint filtering.

## Private and confidential material

Users may choose to research private or confidential material inside an isolated workspace. That is a user-controlled privacy mode, not a censorship mechanism.

Private material must not become public automatically.

The user controls whether material is:

- private;
- shared with a team;
- shared with a recipient;
- published;
- exported;
- deleted.

## Policy outcome

Synoptic is an open research tool.

Its rule is:

> Do not censor the user's research scope. Show the sources, explain the evidence, disclose uncertainty, and let the user decide.

The platform should be transparent about access limitations and technical safety boundaries without restricting lawful subject matter.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 15: OSINT_CAPABILITIES.md

Original path: OSINT_CAPABILITIES.md

BEGIN COMPLETE SOURCE COPY

# Synoptic OSINT Capability Specification

Synoptic should provide a broad, lawful, evidence-preserving OSINT capability.

OSINT means intelligence produced from publicly available, legally accessible information. Synoptic must not treat OSINT as permission to access private accounts, bypass authentication, exploit systems, dox people, or conduct unauthorised surveillance.

## 1. OSINT collection

Synoptic should collect and organise publicly accessible information from:

- websites;
- RSS and Atom;
- sitemaps;
- search results where permitted;
- public APIs;
- public documents;
- public reports;
- public datasets;
- newsrooms;
- government portals;
- scientific repositories;
- public repositories;
- software release pages;
- public social and federated sources;
- podcasts;
- video channels;
- livestream metadata;
- public images;
- maps and geospatial datasets;
- public company records;
- public regulatory records;
- public court and legislative information where legally available;
- public infrastructure records;
- user-provided files and URLs.

Every collection job must retain source URL, collection time, access route, source type, content hash, and processing history.

## 2. Source discovery

Given a subject, entity, location, domain, organisation, incident, or question, Synoptic should discover:

- official sources;
- primary documents;
- specialist publications;
- local sources;
- regional sources;
- technical sources;
- academic sources;
- public datasets;
- relevant social accounts;
- public video and podcast channels;
- related organisations;
- source citations;
- alternate terminology;
- translations and aliases.

Discovered sources must be ranked by relevance, authority, freshness, independence, geographic coverage, accessibility, and duplication.

The user must see why each source was discovered and be able to approve or reject it.

## 3. Entity and identity research

Synoptic should support public-source research on:

- organisations;
- companies;
- products;
- software projects;
- public officials;
- public figures;
- researchers;
- authors;
- publishers;
- domains;
- accounts;
- locations;
- events;
- aliases and names.

Entity resolution should support:

- aliases;
- spelling variants;
- translations;
- usernames;
- organisation names;
- domain relationships;
- public biographies;
- public affiliations;
- employment and publication history;
- source-backed relationships;
- confidence and ambiguity.

The platform must avoid automatically merging people or entities solely because names look similar.

It must not be used to expose private individuals, publish personal addresses, or create harassment dossiers.

## 4. Company and organisation intelligence

For public organisations and companies, Synoptic can track:

- official websites;
- leadership pages;
- public filings;
- press releases;
- public contracts;
- public procurement;
- regulatory actions;
- public financial information;
- product announcements;
- hiring pages;
- research publications;
- public repositories;
- suppliers and partners;
- subsidiaries;
- acquisitions;
- ownership records where public;
- public controversies;
- public litigation;
- geographic operations.

Every relationship should be sourced and time-bounded.

## 5. Domain and internet infrastructure OSINT

A defensive, passive infrastructure module may collect:

- RDAP and WHOIS records where available;
- DNS records;
- nameservers;
- mail records;
- certificate transparency records;
- public certificate metadata;
- ASN and BGP information;
- IP ownership;
- public hosting relationships;
- subdomain data from permitted passive sources;
- public software banners and metadata;
- public vulnerability advisories;
- public incident disclosures;
- public security.txt files;
- public repository references.

This module must be passive by default.

It must not perform:

- unauthorised port scanning;
- exploitation;
- credential attacks;
- vulnerability exploitation;
- stealth probing;
- bypassing access controls.

Active security testing belongs in a separately authorised security tool, not in Synoptic's general OSINT mode.

## 6. Social and community OSINT

Where access is permitted, Synoptic can monitor:

- public posts;
- public profiles;
- public channels;
- public forums;
- public communities;
- public comments;
- public hashtags;
- public discussions;
- public links;
- repost and citation relationships.

The system should preserve:

- post URL;
- author identity as displayed publicly;
- publication time;
- edit/deletion status where available;
- engagement metadata;
- media attachments;
- conversation context;
- source platform;
- collection time.

Privacy boundaries must be clear. Synoptic should not encourage mass profiling of private individuals.

## 7. Image and video intelligence

Synoptic should support:

- metadata extraction;
- OCR;
- captions;
- transcript generation;
- keyframes;
- scene changes;
- timestamped claims;
- visible text;
- logos and objects;
- public location clues;
- image similarity;
- perceptual hashes;
- reverse-image-search providers where the user supplies access;
- source-history comparison;
- edit and reupload tracking;
- frame-by-frame annotations.

Derived findings must link to the exact image region, video frame, or timestamp.

The system must distinguish:

- observed visual content;
- OCR;
- model interpretation;
- user annotation;
- verified external evidence.

## 8. Geospatial OSINT

Synoptic should support public geospatial research through:

- maps;
- open street data;
- satellite or aerial imagery where licensed;
- public transport data;
- weather;
- natural-disaster feeds;
- public infrastructure;
- addresses and places;
- administrative boundaries;
- land-use data;
- event locations;
- historical imagery where available;
- user-provided coordinates;
- geotagged public material.

Capabilities should include:

- map layers;
- coordinate lookup;
- geocoding through optional providers;
- reverse geocoding;
- proximity search;
- geofences;
- location timelines;
- route and distance analysis;
- source-linked map markers;
- uncertainty radius;
- historical comparison.

The system must not invent precise locations from weak evidence.

## 9. Document and public-record research

Synoptic should support:

- government reports;
- court documents;
- regulatory filings;
- procurement records;
- policy documents;
- research papers;
- corporate reports;
- public meeting minutes;
- budgets;
- legislation;
- technical standards;
- public datasets;
- archived webpages.

Processing should preserve:

- document version;
- publication date;
- page number;
- section;
- table;
- figure;
- source URL;
- download time;
- document hash;
- extracted text;
- OCR status;
- translation status.

## 10. Repository and technical OSINT

Synoptic should track public code and technical ecosystems:

- repositories;
- commits;
- branches and releases;
- issues;
- pull requests;
- security advisories;
- package releases;
- dependency changes;
- maintainers;
- documentation;
- standards;
- technical papers;
- changelogs;
- CVEs and advisories;
- public build artifacts.

Users should be able to follow a technology, project, organisation, package, vulnerability class, or ecosystem.

## 11. Timeline reconstruction

Synoptic should reconstruct events from multiple sources.

A timeline should include:

- first known observation;
- publication and collection times;
- event time where different;
- source sequence;
- updates;
- corrections;
- deleted or unavailable items;
- corroboration;
- contradictions;
- confidence;
- gaps;
- related entities;
- user annotations.

The timeline must distinguish what happened from when someone reported it.

## 12. Claim and narrative analysis

Synoptic should let users track claims.

A claim may be:

- supported;
- partially supported;
- contradicted;
- unresolved;
- superseded;
- withdrawn;
- user-entered;
- source-stated;
- model-generated.

Each claim should link to:

- supporting evidence;
- contradicting evidence;
- source statements;
- publication times;
- related claims;
- reviewer notes;
- confidence;
- status history.

The system must not automatically declare a claim true or false without showing the evidence.

## 13. Source triangulation

For important findings, Synoptic should compare:

- independent sources;
- first-party statements;
- eyewitness or local reporting where public;
- official documents;
- specialist analysis;
- media reports;
- historical records;
- visual evidence;
- timestamps;
- geographic consistency;
- technical consistency.

It should identify when multiple sources are simply copying the same origin. Ten syndicated copies do not equal ten independent confirmations.

## 14. Disinformation and manipulation analysis

Synoptic may help users analyse public information quality through:

- duplicate detection;
- source-chain tracking;
- publication timing;
- edited-page history;
- account and content history;
- coordinated phrasing;
- repeated claims;
- missing context;
- image and video reuse;
- conflicting dates;
- suspicious attribution;
- correction history;
- provenance gaps.

This should be presented as evidence and indicators, not as an automatic political truth machine.

## 15. Dark-web and restricted-source boundary

Synoptic should not include unauthorised access to private systems, stolen accounts, credential markets, or illicit data.

If a future module handles publicly reachable onion services or legally obtained restricted material, it must be:

- explicitly enabled;
- isolated;
- legally reviewed;
- source-attributed;
- access-logged;
- subject to strict retention;
- protected against malware;
- separated from ordinary public-source workflows.

The default product should focus on lawful public sources and user-provided material.

## 16. OSINT case management

An OSINT investigation workspace should include:

- case name;
- objective;
- scope;
- legal and ethical constraints;
- entities;
- locations;
- research questions;
- source list;
- collection history;
- evidence;
- claims;
- timeline;
- tasks;
- analysts;
- review states;
- confidence;
- report;
- publication decision;
- retention deadline.

Users should be able to freeze evidence, record changes, and export a complete case bundle.

## 17. OSINT reporting

Reports should support:

- executive summary;
- scope and methodology;
- key findings;
- source table;
- evidence links;
- timeline;
- entity relationships;
- geospatial views;
- confidence and uncertainty;
- limitations;
- competing explanations;
- appendices;
- redaction;
- citation export;
- revision history.

Reports must label:

- directly observed information;
- source claims;
- analyst assessments;
- model-generated text;
- unresolved issues.

## 18. OSINT automation

Users may automate:

- source discovery;
- source health checks;
- entity updates;
- domain certificate changes;
- new releases;
- new public filings;
- new videos;
- new papers;
- new public incidents;
- timeline updates;
- contradictions;
- source disappearance;
- report generation;
- scheduled briefings.

Automation must show the trigger, input, processing, output, and action taken.

## 19. OSINT safety controls

The platform must include:

- consent and privacy warnings;
- source-use restrictions;
- public/private workspace boundaries;
- anti-doxxing controls;
- restricted personal-data handling;
- rate limits;
- audit logs;
- safe file processing;
- malware isolation;
- retention controls;
- role permissions;
- abuse reporting;
- export redaction;
- publication review;
- clear legal and ethical boundaries.

## 20. OSINT completion criteria

Synoptic has a rounded OSINT capability when users can:

- define an investigation or monitoring objective;
- automatically discover relevant public sources;
- collect text, video, audio, images, documents, APIs, repositories, and geospatial data;
- resolve entities without careless identity merging;
- reconstruct timelines;
- map relationships;
- compare perspectives;
- triangulate evidence;
- track claims;
- identify contradictions and provenance gaps;
- monitor passive infrastructure data;
- collaborate securely;
- generate a cited report;
- preserve an auditable evidence package;
- work without paid providers;
- run locally or on a self-hosted server;
- operate within clear legal, privacy, and safety boundaries.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 16: PLATFORM_COMPLETION_SPEC.md

Original path: PLATFORM_COMPLETION_SPEC.md

BEGIN COMPLETE SOURCE COPY

# Synoptic Platform Completion Specification

This document adds the remaining platform capabilities required for Synoptic to become a complete, dependable, cross-platform information system.

## 1. Universal search and evidence-linked answers

Synoptic should search across every supported modality:

- articles;
- webpages;
- RSS and Atom;
- video transcripts;
- audio transcripts;
- PDFs;
- office documents;
- images and OCR;
- repositories;
- APIs;
- notes;
- annotations;
- claims;
- timelines;
- incidents;
- research projects;
- local files.

Search should support:

- exact terms;
- phrases;
- Boolean logic;
- entity searches;
- semantic similarity;
- date ranges;
- source filters;
- modality filters;
- location filters;
- language filters;
- workspace filters;
- evidence type;
- confidence;
- saved searches.

Users should be able to ask questions over their collected evidence.

Answers must:

- cite the exact supporting observations;
- link to the original source;
- show timestamps or page locations;
- distinguish facts from inference;
- identify contradictory evidence;
- disclose whether a local or external model was used;
- state when evidence is insufficient;
- work without AI through normal search and filtering.

## 2. Multilingual support

Synoptic should support information across languages.

Capabilities should include:

- language detection;
- language-aware tokenisation;
- translated search terms;
- synonyms and aliases across languages;
- optional machine translation;
- original and translated text side by side;
- source-language filtering;
- multilingual topic matching;
- language-specific ranking;
- translation provenance;
- user-selected preferred languages.

Original material must always remain available. Translations are derived content and must be labelled as such.

External translation providers must be optional. Local translation models should be supported where practical.

## 3. Geospatial intelligence

Synoptic should treat location as a first-class property.

Capabilities should include:

- location extraction;
- place/entity disambiguation;
- coordinates;
- country, region, city, and neighbourhood;
- geofenced workspaces;
- map views;
- location timelines;
- nearby-source discovery;
- region-specific alerts;
- affected-area views;
- travel or movement observations where source data supports them.

Location claims must include their source and confidence. The system must not invent precise coordinates from vague text.

## 4. Time-series analysis

Synoptic should make change visible over time.

Capabilities should include:

- activity volume;
- topic frequency;
- entity mentions;
- source activity;
- event velocity;
- first and last appearance;
- recurring patterns;
- sudden spikes;
- quiet periods;
- historical comparisons;
- before-and-after views;
- time-window filters;
- scheduled snapshots;
- change-point suggestions.

Charts must link back to the observations behind them.

## 5. Perspective and source comparison

Synoptic should help users compare perspectives without pretending that one numeric score represents truth.

The system can compare:

- geographic coverage;
- source type;
- institutional versus independent sources;
- first-party versus secondary reporting;
- language;
- publication timing;
- terminology;
- framing;
- omitted or emphasised facts;
- corroboration;
- contradictions.

The UI should show why sources differ and allow users to inspect each original source.

It must not automatically label a source as true or false solely from political orientation, popularity, or volume.

## 6. Source catalog and sharing

Synoptic should support reusable source collections.

Users and organisations may create:

- source packs;
- connector packs;
- field templates;
- research templates;
- alert templates;
- dashboard layouts;
- investigation workflows;
- public source directories.

Every shared pack should include:

- creator;
- version;
- sources;
- permissions;
- update history;
- license;
- access requirements;
- paid-provider dependencies;
- known limitations;
- import and removal controls.

Users must be able to inspect a pack before installing it.

## 7. CLI, API, MCP, and automation

Synoptic should be usable from other tools.

Interfaces should include:

- REST API;
- WebSocket or Server-Sent Events;
- command-line interface;
- Python client;
- webhooks;
- scheduled jobs;
- automation actions;
- MCP server;
- export pipelines;
- local scripting;
- event subscriptions.

Users should be able to:

- create and update workspaces;
- add sources;
- trigger ingestion;
- search observations;
- fetch evidence;
- create research tasks;
- export reports;
- subscribe to alerts;
- query timelines;
- integrate Synoptic with other assistants and systems.

API access must use scoped credentials, rate limits, audit logs, and revocation.

## 8. Browser and mobile capture

Users should be able to capture material while browsing.

Planned capture tools:

- browser extension;
- bookmarklet;
- share target;
- mobile share sheet;
- screenshot capture;
- selected-text capture;
- page archiving where permitted;
- video URL capture;
- podcast episode capture;
- local file import;
- note and annotation capture.

Captured material should record:

- original URL;
- title;
- source;
- timestamp;
- selected text;
- screenshot where applicable;
- user note;
- workspace;
- tags;
- access and licensing state.

## 9. Personal knowledge layer

Synoptic should connect monitoring with the user's own information.

Optional integrations:

- browser bookmarks;
- email;
- newsletters;
- calendars;
- task managers;
- local notes;
- Markdown repositories;
- Obsidian;
- Notion;
- local folders;
- exported chats;
- personal databases;
- project management tools.

Personal content must remain private by default and must not be sent to external providers without explicit permission.

## 10. Data governance

Organisations need control over data lifecycle and access.

Capabilities should include:

- retention policies;
- deletion schedules;
- legal holds;
- consent records;
- source terms;
- data classification;
- workspace-level policies;
- user access reviews;
- data export;
- data deletion;
- audit logs;
- data residency configuration;
- backup retention;
- incident response records;
- report access history.

Sensitive modes, including whistleblowing, need separate policies and isolated storage.

## 11. Administration and observability

Administrators need to understand system health.

The administration layer should expose:

- connector status;
- job queues;
- retries;
- failure reasons;
- source latency;
- rate limits;
- storage use;
- processing duration;
- worker health;
- memory and CPU use;
- database health;
- notification delivery;
- API usage;
- plugin activity;
- audit events;
- backup status;
- migration status.

Diagnostics should not leak source content, private queries, credentials, or whistleblower identity.

## 12. Backup and disaster recovery

Synoptic must be recoverable.

Required capabilities:

- encrypted backups;
- scheduled backups;
- manual backups;
- portable workspace bundles;
- restore verification;
- restore drills;
- database migration tooling;
- version compatibility;
- rollback procedures;
- configuration export;
- secrets recovery policies;
- backup retention;
- selective workspace restore.

A backup that has never been restored successfully must not be considered reliable.

## 13. Abuse prevention

Synoptic may be used for sensitive monitoring, so abuse controls are required.

The platform should address:

- harassment monitoring;
- stalking;
- doxxing;
- mass surveillance;
- malicious source submissions;
- credential theft;
- malware uploads;
- abusive shared workspaces;
- automated spam;
- impersonation;
- unauthorised data collection;
- dangerous publishing.

Controls should include:

- permissions;
- source and workspace visibility;
- rate limits;
- abuse reporting;
- audit logs;
- safe file processing;
- deletion;
- blocked source types;
- admin review;
- consent and privacy warnings;
- safeguards for high-risk features.

The platform should support legitimate public-interest research without becoming a general-purpose surveillance system.

## 14. Accessibility and internationalisation

The entire product should support:

- keyboard navigation;
- screen readers;
- semantic labels;
- high-contrast mode;
- reduced motion;
- scalable text;
- accessible charts;
- captions;
- transcripts;
- colour-independent status;
- right-to-left languages;
- localised dates and numbers;
- timezone-aware timestamps;
- multiple interface languages;
- translated onboarding and help.

## 15. Trust and transparency

Synoptic should explain itself.

Users should be able to see:

- why an item appeared;
- what rule matched;
- which sources were used;
- which sources were unavailable;
- when data was last collected;
- whether data is stale;
- what transformations occurred;
- which model or provider was used;
- what evidence supports an answer;
- what evidence contradicts it;
- what the system does not know.

The product must prefer visible uncertainty over false precision.

## 16. Packaging and deployment

Synoptic should be deployable as:

- local web application;
- desktop application;
- progressive web application;
- mobile application;
- headless server;
- Docker container;
- Docker Compose stack;
- VPS installation;
- home server;
- NAS installation;
- offline bundle;
- organisation-controlled deployment.

Every deployment mode should support:

- upgrades;
- migrations;
- backups;
- health checks;
- logs;
- configuration export;
- rollback where practical;
- data portability.

No deployment should require the hosted Synoptic service to remain available.

## 17. Final product architecture

The complete platform should have these layers:

1. source discovery;
2. connector registry;
3. access-resilience layer;
4. ingestion and scheduling;
5. raw observation storage;
6. parsing and normalisation;
7. evidence and provenance;
8. deduplication and event clustering;
9. knowledge graph;
10. relevance and rules engine;
11. research and incident workspaces;
12. universal search;
13. optional AI processing;
14. alerts and automation;
15. collaboration and permissions;
16. reporting and publishing;
17. administration and observability;
18. backups and recovery;
19. web, desktop, mobile, and API clients.

## 18. Recommended completion order

### Before the dashboard

1. universal observation model;
2. evidence and provenance;
3. connector interface;
4. source discovery;
5. scheduler and job system;
6. source health and access resilience;
7. event clustering;
8. entity and relationship model;
9. Follow, Research, Incident, Field, and Idea models;
10. rules and automation;
11. universal search;
12. evidence-linked answers;
13. alerts and briefings;
14. local document and media ingestion;
15. tests, migrations, backup, and recovery.

### After the backend spine

16. source manager;
17. research workspace;
18. timeline and map views;
19. evidence and verification views;
20. configurable dashboard;
21. collaboration;
22. report builder;
23. deterministic research command layer;
24. evidence packets and constrained-model adapter;
25. browser and mobile capture;
26. voice command and spoken research mode;
27. CLI, API, MCP, and integrations;
25. desktop and mobile packaging;
26. public/private publishing;
27. source catalog and plugin ecosystem.


## 20. Deterministic research, evidence, and constrained-model architecture

Synoptic must treat deterministic research as the primary product path. ALICE/AIML, RiveScript, ChatScript, ELIZA, and finite-state dialogue systems are reference patterns for the rule and conversation layer, not replacements for Synoptic's evidence platform.

The research pipeline is:

```text
source
  -> raw observation
  -> normalized item
  -> item version
  -> evidence fragments
  -> deterministic entities, locations, dates, and numbers
  -> claims, clusters, relationships, and timelines
  -> research questions and reports
```

The current `items` table is a searchable derived record. The completed model must also preserve:

- raw observations;
- item versions;
- exact evidence fragments;
- source and copy lineage;
- claims;
- entities and locations;
- relationships;
- timeline events;
- research projects and questions;
- hypotheses;
- annotations;
- contradictions;
- reports and exports.

Every evidence-backed result must retain its source URL or local reference, publication and collection timestamps, exact text/table/page/slide/timestamp/image-region location where available, transformations applied, and whether it is directly observed, deterministically extracted, model-generated, user-entered, or unresolved.

### Deterministic conversation and command layer

Extend the rule/matching service into a deterministic command layer supporting:

- exact commands and aliases;
- keyword and concept groups;
- wildcards and regular expressions;
- topics, entities, locations, and date ranges;
- source, language, modality, and workspace filters;
- finite-state multi-step research workflows;
- session variables;
- explicit fallbacks;
- explainable rule matches.

Examples include:

- “Compare renewable energy in France and India.”
- “Show what changed in this workspace this week.”
- “Save this item as evidence for question three.”
- “Find contradictory claims about this company.”

The deterministic layer must execute basic commands without a model.

### Constrained small-model layer

AI remains optional. When enabled, a small local model may receive only a bounded evidence packet containing a user question, selected evidence, source metadata, calculated values, and known conflicts.

Permitted model tasks:

- structured field extraction;
- evidence classification;
- claim grouping;
- contradiction explanation;
- answering a question from supplied evidence;
- short cited synthesis;
- identifying unanswered questions.

The model must return structured output containing supporting evidence IDs, contradictory evidence IDs, uncertainty, inference status, and unanswered questions. It must not browse unrestricted material, invent sources, replace original evidence, silently discard contradictions, or make Synoptic unusable when disabled.

The deterministic path must provide search, filtering, comparison, aggregation, timelines, tables, evidence inspection, and exports without model inference.

### Global and multilingual coverage

Research must not be dominated by English-language or single-country sources. Source and observation records must track country, region, language, script, publisher type, source ownership, primary/secondary status, original/translated status, timezone, and geographic scope.

Synoptic must expose coverage gaps and source-lineage duplication. Translations and syndicated copies must not count as independent corroboration. Users must be able to inspect original and translated evidence side by side.

## 21. Voice command and spoken research mode

Synoptic should provide a voice interface for issuing commands and asking research questions.

Voice mode must have three levels:

1. **Push-to-talk command mode** — default, privacy-preserving, and usable with no always-on listener.
2. **Voice research mode** — transcribes a spoken research question, runs the same deterministic query pipeline as text, and reads or displays the cited result.
3. **Optional hands-free mode** — user-enabled only, with an explicit microphone indicator, pause control, local processing preference, and immediate disable control.

Speech input must be provider-neutral:

- browser or operating-system speech recognition when available;
- optional local `whisper.cpp` or equivalent worker;
- optional user-configured remote speech-to-text provider;
- typed-input fallback when speech is unavailable.

The transcript must be preserved as an input record and linked to the resulting command, query, evidence packet, and report. Original audio must be retained only when the user explicitly enables recording.

Voice commands must pass through the same deterministic rule engine as typed commands. They must support:

- create or select a workspace;
- add or discover a source;
- start ingestion;
- search and filter evidence;
- compare entities, countries, dates, or sources;
- save and annotate evidence;
- create research questions;
- build timelines;
- identify contradictions;
- generate or export a cited report;
- read the current result aloud.

Actions that delete data, publish material, transmit private content, change credentials, or trigger external side effects require explicit confirmation. Voice recognition errors must never silently perform destructive or sensitive actions.

Speech output is optional and must be provider-neutral:

- browser/system text-to-speech;
- optional local Piper or equivalent voice;
- optional user-configured remote provider;
- visible text and citations always remain available.

Voice mode must work without an LLM. Spoken commands are transcribed, normalized, matched, validated, and executed deterministically. A small model may be used only for bounded research synthesis after evidence selection.

Required voice audit data includes:

- transcript;
- recognized language;
- recognition provider;
- confidence where available;
- interpreted command;
- confirmation state;
- execution result;
- cited evidence;
- whether audio was stored or discarded.


## 19. Completion definition

Synoptic is complete when a user can:

- describe anything they want to follow or research;
- have Synoptic discover relevant sources;
- collect text, video, audio, images, documents, APIs, live streams, repositories, and local material;
- search and compare the collected evidence;
- detect events, relationships, and changes;
- investigate incidents or ideas;
- collaborate safely;
- receive alerts and briefings;
- create a defensible report;
- publish only what they choose;
- work offline or through resilient routes;
- preserve privacy;
- back up and restore their workspace;
- run the system locally, on a server, or on a mobile/desktop client;
- remain useful without paid data providers or external AI.



## 22. God’s Eye View architectural integration

The live God’s Eye View repository has been audited as an architectural reference. Synoptic must adopt the following patterns while remaining a deterministic, free-first research platform:

- declarative source manifests with coverage, limits, freshness, fallback, attribution, licence, credentials, and kill-switch metadata;
- provider adapters that return normalized snapshots rather than leaking upstream response formats;
- explicit current, stale, partial, fallback, degraded, and unavailable states;
- raw observations, item versions, evidence fragments, claims, entities, locations, timelines, contradictions, and source lineage;
- one typed query/action tool catalog with schemas, structured results, stable errors, cancellation, and interceptors;
- separate tool surfaces for internal workflows, API, MCP, CLI, voice, and administration;
- workflow definitions separated from tool implementations and run records;
- run lifecycle with queued, running, succeeded, failed, and cancelled states;
- immutable renderer-neutral research artifacts;
- explicit point, line, polygon, corridor, area, route, and global scopes;
- geocoded locations with ambiguity, confidence, temporal validity, and source evidence;
- deterministic OSRM/Valhalla-style routing and reachability behind a provider interface;
- transport-neutral voice sessions with push-to-talk, cancellation, confirmation, transcripts, and audit records;
- voice as an interface to the deterministic command layer, not a separate AI assistant;
- MCP as a thin adapter around the canonical tool catalog;
- fixed provider registries, SSRF protection, redirect validation, quotas, timeouts, byte limits, and server-side credentials;
- machine-readable licence and attribution governance for every source;
- lazy loading, bounded queues, provider budgets, cache policy, and workload-aware resource adaptation;
- contract, fixture, deterministic integration, security-negative, geospatial, voice, browser, deployment, and recovery tests.

The full phase-by-phase plan is maintained in [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md). No God’s Eye View data, visual stack, cloud voice dependency, or provider-specific implementation is to be imported wholesale without separate technical, security, and licensing review.


## 23. AlternativeTo six-product integration

The God’s Eye View alternative audit expands the completion requirements with:

- normalized event records separate from source items;
- source-family and syndication-aware deduplication;
- deterministic verification states and downgrade/retraction paths;
- reconciliation jobs and historical replay;
- place-and-time research threads;
- geospatial location roles, confidence, and provenance;
- deterministic alerts with corroboration, freshness, geofences, escalation, cooldown, and delivery audit;
- permissioned source/plugin extensions;
- GDELT media-signal ingestion with media-volume bias disclosure;
- durable map layers, user annotations, collections, and visibility controls;
- canonical REST, MCP, CLI, voice, and scheduled-job surfaces;
- optional forecast records with probability history and Brier scoring, kept separate from observed facts;
- source-licence, privacy, security, and resource governance.

The full product-by-product findings and implementation sequence are in [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).


## 24. First-class forecasting

Forecasting is a required Synoptic product subsystem, not merely an optional AI feature.

Synoptic must forecast future incidents, conflicts, disruptions, hazards, and user-defined outcomes from historical and live evidence while clearly separating:

- observed facts;
- deterministic indicators;
- hypotheses;
- forecast probabilities;
- model interpretations;
- resolved outcomes.

The inference-free forecasting path must support explainable historical and live indicators, including event frequency, recurrence, velocity, escalation, geographic spread, source independence, corroboration, seasonality, change points, persistence, missing-data penalties, and leading indicators.

Every forecast must define a precise question, scope, outcome, horizon, baseline, evidence snapshot, assumptions, counterevidence, method, probability, uncertainty, resolution criteria, and later outcome. Forecasts must be versioned and calibrated with backtesting, Brier scores, reliability diagrams, and performance by domain, geography, horizon, and methodology.

Model-assisted forecasting is optional and must be bounded, validated, provenance-linked, and visibly distinct from deterministic forecasting. Synoptic must never present forecasts as certainties or operational guarantees.


## 25. Complete capability and operational scope

Synoptic is a general-purpose, local-first, free-first information, research, incident, field, idea, and forecasting platform. Its five shared workflow modes are Follow, Research, Incident, Field, and Idea.

Completion now also requires:

- multimodal and repository source coverage;
- exact evidence locators and full provenance;
- source-family independence and verification;
- event/entity/location/timeline modelling;
- humanitarian and disaster coordination;
- offline field workflows and queued synchronization;
- secure tip-line isolation;
- MISP/OpenCTI interoperability where appropriate;
- route-aware geospatial analysis;
- deterministic alerts and forecast calibration;
- REST, MCP, CLI, voice, and deployment parity;
- honest free-first and model-disabled operation.

The platform must remain public-interest research and coordination software, not a tactical targeting system, intrusion framework, covert surveillance system, or safety guarantee. The full scope and revised implementation order are maintained in [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 17: PLATFORM_IMPLEMENTATION_LEDGER.md

Original path: PLATFORM_IMPLEMENTATION_LEDGER.md

BEGIN COMPLETE SOURCE COPY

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
| Search | Partial | SQLite FTS and deterministic source/language/country/date filtering exist; universal modality, Boolean, semantic, location, evidence, and confidence search do not. |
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
| Timelines/time series/change points | Partial | Basic timeline API exists; activity, spikes, comparisons, snapshots, and change points do not. |
| Source/perspective comparison | Planned | Source metadata/coverage metrics exist; framing, omissions, comparison, and diversity controls do not. |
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

## Phase 0 qualification update — 2027-01-02T00:36Z

Source metadata reconciliation is now implemented: editing a source updates
already-collected item language, country, geographic scope, and indexed search
metadata, with a regression test. The complete local backend suite now reports
115 passed. G0 remains OPEN pending the remaining Phase 0 work and final
archive/hash refresh.

## Phase 0 qualification update — 2027-01-02T00:42Z

The schema/evidence batch is now verified. Versioned migration tracking was
added, legacy `evidence_locations.evidence_id UNIQUE` schemas are rebuilt
safely, multiple typed locations per evidence fragment are supported, and the
plural locations API is available. The complete local backend suite reports
116 passed. GitHub Actions runs 193, 194, and 195 passed. G0 remains OPEN only
because the remaining Phase 0 transaction-boundary, final archive/hash,
browser/security/accessibility/offline/API-contract, and other explicitly
listed qualification work is not complete.

# 15. Phase 0 live status — 2027-01-02T00:31Z

This is the newest authority section and supersedes the earlier Phase 0 table
where the table still says Planned for work now evidenced below.

| ID | Current status | Evidence / remaining boundary |
|---|---|---|
| SYN-P0-001 | Partial | Repository inventory and authoritative roadmap are present; archive hashes and final post-merge inventory still need refresh. |
| SYN-P0-002 | Partial | Ledger and roadmap authority are present; the ledger still needs a final post-merge status reconciliation. |
| SYN-P0-003 | Partial | Supporting documents point to ROADMAP.md; final stale-claim sweep remains. |
| SYN-P0-004 | Implemented for the current catalog slice | Atom/weather/ReliefWeb schema and dispatch paths are tested; FIRMS/API-key behavior and full source-family reconciliation remain. |
| SYN-P0-005 | Partial | Exception-safe lock/run cleanup, parser failure visibility, duplicate provenance, outbound URL policy, and search failure behavior are implemented and tested. Versioned migrations, complete transaction boundaries, evidence multiplicity, and source-metadata change semantics remain. |
| SYN-P0-006 | Implemented for the current baseline | Isolated test fixtures and route/failure qualification exist; browser, accessibility, security, migration, offline, API-contract, and full end-to-end suites remain. |
| SYN-P0-007 | Partial | Workflow/geospatial frontend, import utility tests, PWA build, and safety/truthfulness changes are merged; full browser interaction, offline persistence/sync, accessibility, and voice qualification remain. |
| SYN-P0-008 | Partial | Debian, Docker, Compose, dependency, and CI qualification changes are merged; the post-merge GitHub Actions run must pass and installed-package/runtime evidence must be recorded. |
| SYN-P0-009 | Partial | Consolidated roadmap archive exists; it must be regenerated from the merged main tree and its source hashes refreshed. |
| SYN-P0-010 | Open | Local evidence: `python -m pytest -q` — 114 passed; frontend `npm run build` — passed. GitHub Actions run 179 is the required post-merge Debian/Docker gate and remains in progress at this record. |

## Phase 0 lock decision

G0 remains OPEN. No Phase 1 work has started. The next permitted work is only
the remaining Phase 0 reconciliation, qualification, archive refresh, and gate
closure evidence above. PRs 2 and 3 are merged into main, but merging them does
not close G0 by itself.

# 16. Phase 0 qualification update — 2027-01-02T00:34Z

GitHub Actions run 184 (`Preserve executable Debian packaging scripts`) passed
the post-merge Debian/Docker qualification gate after restoring executable
modes on both Debian launcher scripts. The gate sequence now has local backend
evidence (`114 passed`), a passing frontend production/PWA build, and a passing
post-merge packaging/deployment workflow. G0 remains OPEN because the final
archive/hash refresh and the remaining migration, transaction, evidence,
metadata, browser, security, accessibility, offline, and API-contract work are
not yet complete.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 18: PLATFORM_INTEGRATION_RESEARCH.md

Original path: PLATFORM_INTEGRATION_RESEARCH.md

BEGIN COMPLETE SOURCE COPY

# Synoptic Platform Integration Research

## Scope

This document covers what Synoptic needs beyond the already-integrated lightweight feed/source-management work.

The goal is not to add a collection of unrelated applications. The goal is to identify the smallest coherent set of capabilities that makes Synoptic a genuinely global, multilingual, free-first monitoring and research platform.

FreshRSS-derived work is already treated as one ingestion subsystem. This document does not redefine Synoptic as a feed reader.

## Executive decision

Synoptic needs these platform capabilities:

1. A universal observation and evidence model.
2. Full-text search and local indexing.
3. Global, multilingual source discovery.
4. A connector/plugin system.
5. A durable scheduler with retry and backoff.
6. Document, webpage, image, audio, and video extraction.
7. Entity and relationship modelling.
8. Maps and geospatial observations.
9. Free public-data connectors from multiple regions.
10. Alerts and notifications.
11. Offline and low-bandwidth operation.
12. Authentication, secrets management, and encrypted exports.
13. Provenance, corroboration, uncertainty, and source-diversity controls.
14. A deployment profile that stays small by default and adds heavy services only when requested.

The most important non-technical requirement is global coverage. Synoptic must not silently equate “important” with “English-language,” “US-based,” “French,” “Western,” or “major commercial media.”

## Global and non-biased source strategy

### The problem

A dashboard can be technically international while still being biased because it:

- searches only English;
- ranks sources by traffic or popularity;
- uses only US or European APIs;
- translates everything into English before ranking;
- treats one wire service as the truth;
- uses one geopolitical taxonomy;
- silently excludes local or state-aligned media;
- displays coverage volume as importance;
- confuses corroboration with repetition;
- uses a single provider's event labels;
- shows countries with more indexed internet content as more active.

Synoptic must make those failure modes visible and configurable.

### Required source dimensions

Every source must carry structured metadata:

- publication country or territory;
- source operating country or territory;
- language and script;
- regional edition;
- ownership or publisher information where known;
- source type;
- geographic coverage;
- topic coverage;
- editorial or institutional category;
- access method;
- licensing and reuse status;
- collection reliability;
- update frequency;
- known limitations;
- whether the source is primary, secondary, official, community, or user-provided.

A source can cover a country without being located there. Those are different fields and must not be collapsed.

### Global source discovery

Discovery must work from:

- a URL;
- a topic;
- a person or organisation;
- a place;
- a country or territory;
- a language;
- a script;
- an incident;
- an event type;
- a source category;
- a user-provided source list;
- an API key;
- a local file or dataset.

The discovery engine should generate candidates in multiple languages and regions before ranking them. For a topic connected to a place, it should search:

1. local language(s) of the place;
2. regional lingua francas;
3. international languages;
4. neighbouring-country sources;
5. diaspora and transnational sources;
6. official and institutional sources;
7. independent media and community sources;
8. specialist sources;
9. archives and historical sources.

The user must see the discovery queries and candidate reasons. There must be no hidden “global relevance” score that cannot be inspected.

### Source diversity controls

The workspace must support diversity constraints such as:

- minimum number of languages;
- minimum number of countries or territories;
- maximum number of sources from one publisher group;
- minimum number of source categories;
- local-source preference;
- primary-source preference;
- official-source inclusion;
- independent-source inclusion;
- regional balance;
- translation required or disabled;
- English-only mode explicitly selected by the user rather than silently assumed.

Diversity is not the same as truth. The UI should show “source diversity” separately from “evidence strength.”

### Coverage map

Every workspace should be able to display:

- countries and territories represented;
- languages represented;
- sources by region;
- source category distribution;
- gaps caused by unavailable or blocked sources;
- translation coverage;
- sources that are only repeating another source;
- publication delay by region;
- collection failures by region.

A map with no sources from a region must say “no coverage collected,” not “nothing happened there.”

### Global ranking principles

Default ranking must not be based only on:

- source popularity;
- number of articles;
- English-language availability;
- publisher size;
- social engagement;
- commercial search-engine rank.

Instead, ranking should combine configurable signals:

- direct relevance to the user’s scope;
- recency;
- source diversity;
- independent corroboration;
- primary-source status;
- geographic relevance;
- language coverage;
- novelty;
- evidence completeness;
- source reliability history;
- uncertainty and contradiction;
- user-defined priorities.

All ranking weights must be inspectable and editable.

## Recommended core architecture

```
User intent
  -> multilingual query expansion
  -> global source discovery
  -> source candidate review
  -> connector selection
  -> collection
  -> normalization
  -> language and region detection
  -> deduplication and clustering
  -> evidence and provenance records
  -> entities, claims, events and relationships
  -> workspace views, alerts, maps, timelines and exports
```

The central object is an observation, not an article.

### Observation

An observation can be:

- an article;
- a feed entry;
- a webpage snapshot;
- a video;
- an audio recording;
- a transcript segment;
- an image;
- an OCR region;
- a PDF page;
- a spreadsheet row;
- a repository event;
- an API record;
- a geospatial event;
- a user note;
- a local file;
- a live-stream metadata update.

Every observation must retain:

- original source;
- canonical URL or local reference;
- raw metadata;
- collection time;
- publication or event time;
- language;
- geographic scope;
- content hash;
- extraction method;
- transformation history;
- access and license notes;
- related observations;
- confidence and uncertainty.

## 1. Search and indexing

### Integrate now

Use SQLite FTS5 as the default local search layer.

SQLite FTS5 provides full-text indexing, tokenizers, prefix search, ranking hooks, and a small deployment footprint. It fits Synoptic’s SQLite-first design and avoids making Elasticsearch or OpenSearch mandatory.

Index:

- titles;
- summaries;
- extracted webpage text;
- transcripts;
- OCR text;
- document text;
- entity names;
- aliases;
- source names;
- locations;
- tags;
- user notes;
- claims and evidence descriptions.

Search must support:

- exact phrases;
- Boolean operators;
- prefix search;
- source filters;
- language filters;
- country/territory filters;
- date ranges;
- source type;
- workspace;
- entity;
- event;
- evidence status;
- saved searches.

### Optional later

OpenSearch or Meilisearch may become optional external search backends for installations with millions of observations. They must not be required by the default deployment.

### Do not add now

Do not add Elasticsearch, OpenSearch, Kafka, or a distributed vector database to the default stack. They increase memory, deployment complexity, and failure modes before Synoptic has the data model that would justify them.

## 2. Global web and research discovery

### SearXNG connector

SearXNG is a useful optional search connector because it is self-hostable, supports many search services, does not require user profiling, and exposes an HTTP search API with JSON/RSS output when enabled.

Use it for:

- multilingual web discovery;
- user-triggered research searches;
- source candidate generation;
- region- and language-specific searches;
- fallback discovery when an API is unavailable.

Do not depend on a public SearXNG instance. The user should be able to configure a self-hosted instance, a trusted remote instance, or disable it.

### GDELT connector

GDELT is valuable as one global discovery and event-context connector. Its data includes multilingual news coverage, event data, geographic data, and near-real-time APIs.

Use GDELT for:

- global event discovery;
- cross-language coverage comparison;
- article and document candidate discovery;
- geographic mention context;
- identifying coverage gaps;
- initial World Now signals.

Do not treat GDELT as the authoritative truth or as the only news source. It is an index and analysis source with its own extraction and coverage biases.

### Common Crawl connector

Common Crawl provides free web-crawl indexes and archived captures.

Use it for:

- historical page recovery;
- source-change comparison;
- locating older versions of public pages;
- research into removed or changed public material;
- URL existence and capture history.

Use it on demand, not as a continuous bulk crawler. Respect archive terms and source rights.

### Wikidata connector

Wikidata Query Service provides SPARQL queries and downloadable structured results.

Use it for:

- entity aliases;
- multilingual labels;
- country and territory relationships;
- organisation and person identifiers;
- geographic hierarchies;
- disambiguation;
- linking observations to stable entity IDs.

Wikidata should enrich observations, not decide what is true.

## 3. Multilingual processing

### Required baseline

Language and script detection must occur before ranking and summarization.

Store:

- original language;
- detected language confidence;
- script;
- translated text, if generated;
- translation model or provider;
- translation confidence;
- original text reference.

Search should query original text and translated text separately.

### Free-first translation architecture

Use a provider interface with:

- local translation models as optional workers;
- user-provided translation APIs;
- remote provider keys;
- no-translation fallback.

Translation must never overwrite original text. The user must be able to compare original and translated passages.

### Query expansion

For a user query, Synoptic should generate variants using:

- known aliases;
- transliteration;
- native scripts;
- country names and local place names;
- historic names;
- abbreviations;
- spelling variants;
- user-approved translations.

The user must be able to inspect and remove generated terms.

### Ranking warning

Translated duplicates must not count as independent corroboration. The system needs a source-lineage graph so ten translations or syndicated copies do not appear to be ten independent sources.

## 4. Documents and file extraction

### Apache Tika connector

Apache Tika is a strong optional document-extraction worker because it detects and extracts text and metadata from many file formats through a common interface.

Use it for:

- PDF;
- Word and OpenDocument documents;
- spreadsheets;
- presentations;
- archives;
- email-like files;
- embedded metadata;
- MIME detection.

Run Tika in a separate process or optional container with explicit size, time, recursion, and memory limits. Do not expose an unrestricted Tika server.

### Core document model

Store:

- original file hash;
- MIME type;
- file metadata;
- extracted text;
- page/slide/sheet coordinates;
- extraction errors;
- OCR status;
- source and license;
- derivative references.

## 5. Video and audio

### yt-dlp metadata connector

Use yt-dlp as an optional metadata and permitted-media connector. It supports many public video/audio sites and exposes titles, channels, dates, descriptions, chapters, subtitles, and source URLs.

Default behavior:

- metadata first;
- captions where permitted;
- original-source links;
- no automatic downloading;
- no DRM bypass;
- no credential harvesting;
- user-controlled local download only.

The connector should expose a clear “metadata only,” “captions,” and “download local copy” mode.

### whisper.cpp worker

Use whisper.cpp as an optional local transcription worker because it supports CPU-only inference, quantization, VAD, and multiple platforms.

Use it for:

- user-provided media;
- permitted local downloads;
- live audio that the user is authorized to process;
- timestamped transcript segments.

Transcripts must link back to exact time ranges. Transcription is an interpretation and must not be treated as verbatim certainty.

### FFmpeg worker

FFmpeg should be an optional worker for:

- converting user-provided media;
- extracting audio;
- generating low-bandwidth previews;
- segmenting local recordings;
- normalizing formats.

It should not be required for the basic dashboard.

## 6. OCR and image analysis

### Tesseract connector

Tesseract is an appropriate free/local OCR option for images and scanned documents. Use it as an optional worker with language packs selected by the workspace.

Store:

- OCR text;
- language and model;
- confidence;
- bounding boxes;
- source image hash;
- page or region;
- preprocessing steps.

OCR results must be displayed as extracted text, not silently merged into source text.

### Image metadata

Implement deterministic image handling before AI vision:

- EXIF metadata;
- perceptual hash;
- dimensions;
- MIME detection;
- duplicate detection;
- reverse-reference links;
- optional thumbnails;
- user-controlled stripping of metadata for exports.

## 7. Entity and relationship intelligence

### Use a general graph model

Synoptic needs entities and relationships for all fields, not just cybersecurity.

Entities can include:

- people;
- organisations;
- companies;
- projects;
- products;
- software;
- places;
- countries and territories;
- events;
- incidents;
- laws;
- standards;
- vessels;
- aircraft;
- datasets;
- claims;
- media objects.

Relationships must have:

- subject;
- predicate;
- object;
- source evidence;
- observed time;
- confidence;
- creator;
- status;
- contradiction links.

### STIX/MISP/OpenCTI compatibility

Do not install OpenCTI or MISP as required Synoptic services. They are large systems with domain-specific models and deployment costs.

Instead, implement optional import/export adapters for:

- STIX 2.1 bundles;
- TAXII collections;
- MISP events and objects;
- OpenCTI feeds where configured.

Borrow from OpenCTI:

- graph relationships;
- structured entities;
- investigation views;
- labels and taxonomies;
- exportable investigations.

Borrow from MISP:

- signed and shareable intelligence;
- warning lists;
- taxonomies;
- granular sharing controls;
- API-driven workflows.

Use these as interoperability formats, not as Synoptic’s complete product model.

## 8. OSINT and investigation capabilities

### Integrate as controlled connectors

Synoptic should support research connectors for:

- DNS and certificate transparency;
- domain and IP metadata;
- public repository activity;
- public corporate registries;
- sanctions and public watchlists;
- public datasets;
- archive captures;
- image and document analysis;
- public social and federated sources;
- geospatial data;
- public event feeds.

Each connector must declare:

- required credentials;
- domains contacted;
- data collected;
- rate limits;
- whether it is passive or active;
- legal and usage limitations;
- output schema;
- resource cost.

### SpiderFoot and Aleph lessons

SpiderFoot demonstrates modular OSINT collection, correlation rules, CLI/API operation, and SQLite-backed results.

Aleph demonstrates document and entity search, dataset containers, secure upload workflows, relationship graphs, timelines, and cross-dataset comparisons.

Synoptic should borrow those product ideas, not embed either platform as a dependency.

### Do not add

Do not add active scanning, exploitation, credential attacks, or intrusive collection. Synoptic is a public-source research and awareness platform. Connectors must remain passive unless a user explicitly configures an authorized external data source.

## 9. Geospatial intelligence

### MapLibre

Use MapLibre for the map UI because it is open source, cross-platform, and can render vector or raster tiles.

The map layer must support:

- markers;
- tracks;
- polygons;
- uncertainty circles;
- time sliders;
- source filters;
- country and language overlays;
- offline tile packages;
- attribution;
- low-bandwidth rendering.

### OpenStreetMap

Use OpenStreetMap data with proper attribution and license handling.

Use Nominatim for low-volume, user-triggered geocoding only, with caching and a switchable provider. Do not send periodic or bulk requests to the public Nominatim service.

Use Overpass for targeted read-only queries. For larger areas or repeated use, allow a self-hosted or downloadable regional dataset.

### GeoJSON

Make GeoJSON the interchange format for public geospatial observations and map layers.

### Public geographic connectors

Add optional connectors for:

- GDACS disaster alerts;
- USGS earthquake feeds;
- NASA FIRMS fire detections;
- ReliefWeb reports and disaster records;
- weather and severe-weather providers;
- user-provided KML, GeoJSON, GPX, CSV, and shapefiles converted locally.

These are global situational-awareness inputs, not military targeting data.

## 10. Global public-data connectors

The first connector pack should be international and balanced:

| Connector | Purpose | Key requirement | Default |
| --- | --- | --- | --- |
| GDELT | Global news/event discovery | None for basic APIs | Enabled as optional source |
| SearXNG | Multilingual web discovery | Configured instance | Optional |
| Wikidata | Multilingual entities and aliases | None | Optional |
| Common Crawl | Historical public-page recovery | None | On demand |
| GDACS | Global disaster alerts | None | Optional |
| USGS | Global earthquake data | None | Optional |
| NASA FIRMS | Satellite fire detections | Free MAP_KEY | Optional |
| ReliefWeb | Humanitarian reports/disasters | Approved appname | Optional |
| OSM/Overpass | Global geographic context | Rate limits/self-hosting | Optional |
| Open-Meteo or national weather feeds | Weather and forecasts | Provider-specific | Optional |
| Public government feeds | Country-specific official data | Varies | User/workspace selected |
| Public broadcasters and local media | Regional coverage | Source-specific | User-discovered |

No connector should be called “the global truth.” Each must expose its country, language, scope, limitations, and data provenance.

## 11. Scheduling and collection

### APScheduler

Use a persistent scheduler for:

- interval collection;
- cron schedules;
- one-time research jobs;
- WebSub renewals;
- archive checks;
- alert evaluation;
- report generation;
- cleanup and retention.

The scheduler must store jobs in SQLite by default, use explicit stable IDs, survive restarts, and handle missed runs with configurable misfire policy.

### Collection policy

Every source gets:

- schedule;
- timeout;
- concurrency limit;
- rate limit;
- retry count;
- exponential backoff;
- conditional request state;
- last success;
- last failure;
- next attempt;
- bytes and latency;
- parser version;
- health status.

Manual “Run update” may override backoff once, but it must show that it did so.

## 12. Alerts and notifications

### Core

Implement in-app alerts first:

- new matching observation;
- source failure;
- contradiction;
- geographic event;
- keyword/entity match;
- threshold change;
- scheduled digest;
- collection gap.

### Web Push

The PWA can use the browser Push API for opt-in notifications. Subscriptions are sensitive capability URLs and require CSRF protection and secure storage.

### ntfy

ntfy is the preferred optional notification connector because it can be self-hosted, supports simple HTTP publishing, works with limited connectivity, and can deliver to mobile clients.

### Matrix

Matrix is a useful optional collaboration and secure notification connector. It supports client-server synchronization, access tokens, and optional end-to-end encryption.

Do not require Matrix for the core application.

## 13. Authentication, secrets, and encryption

### Single-user default

A local single-user installation should work without an external identity provider.

It still needs:

- local account or installation password;
- secure session cookies;
- CSRF protection for state changes;
- rate limits on login and upload;
- role separation if multiple users are enabled;
- secure file permissions;
- audit events.

### Optional multi-user

Add OIDC support later for installations that need accounts, teams, or institutional deployment. Do not make an external identity provider mandatory.

### API keys

Never store raw API keys in ordinary source configuration records.

Use:

- environment variables for simple deployments;
- encrypted local secret storage for the single-user mode;
- OpenBao integration as an optional advanced secret backend;
- redacted logs;
- key rotation and delete controls.

OpenBao is suitable for installations needing centralized, auditable, identity-based secret management. It should not be part of the default stack.

### Sensitive exports

Use age-compatible encryption for:

- whistleblowing submissions;
- encrypted research bundles;
- API-key exports;
- private workspace backups;
- secure handoff packages.

Encryption keys must not be stored beside the encrypted bundle.

## 14. Offline and field operation

### Required

The frontend must provide:

- service-worker caching;
- cached workspace shell;
- cached recent observations;
- offline search over the local cache;
- queued notes and source edits;
- replay after reconnect;
- sync cursors;
- conflict detection;
- low-bandwidth automatic adaptation;
- manual export of a field briefing.

### Local storage

Use IndexedDB for browser-side cache and queues. Keep SQLite as the authoritative server-side store.

### Synchronization model

Use:

- workspace ID;
- client ID;
- monotonic cursor;
- changed-since API;
- idempotency keys;
- last-write or explicit conflict handling;
- upload queue;
- retry state;
- local audit trail.

## 15. Access resilience

Implement a connector abstraction for:

- user-owned HTTP proxy;
- Tor SOCKS proxy;
- remote collector;
- alternate source mirror;
- cached archive;
- local file import;
- delayed upload;
- store-and-forward bundles.

The platform may help users reach lawful public data through configured routes. It must not bypass authentication, DRM, paywalls, access controls, or source restrictions.

The UI must report:

- direct route failed;
- proxy route succeeded;
- archive used;
- content is stale;
- source unavailable;
- source blocked or rate-limited.

## 16. Live sources

Live source support should be metadata-and-link based by default:

- official HLS/DASH/embed URL;
- stream title and provider;
- start time;
- current status;
- language;
- transcript availability;
- authorized player link.

Use hls.js or the native browser player only where the provider permits it. Do not restream third-party content or bypass DRM.

Live inputs should be normalized into observations:

- stream started;
- stream ended;
- title changed;
- description changed;
- transcript segment available;
- source unavailable.

## 17. Whistleblowing and sensitive submissions

This must be a separate security boundary, not a feature bolted into ordinary source ingestion.

Required design:

- separate submission route and storage;
- encryption before persistence where possible;
- minimal metadata;
- no analytics;
- no third-party media;
- strict file-size/type limits;
- malware scanning in isolation;
- submission receipt and follow-up token;
- safe journalist/admin workflow;
- audit trail without revealing submission contents;
- secure deletion and retention policies.

SecureDrop and GlobaLeaks are references for workflow and threat modelling. Synoptic should not claim to replace them until the secure submission path has been independently audited.

## 18. Resource assessment

Automatic assessment should drive:

- polling frequency;
- media loading;
- transcription availability;
- OCR worker activation;
- map detail;
- result size;
- cache strategy;
- sync batch size;
- concurrent connectors.

Assessment inputs:

- CPU and memory;
- browser capabilities;
- storage;
- connection type;
- latency;
- bandwidth;
- online/offline state;
- server capacity;
- worker availability.

No heavy service should be silently activated on a low-resource device.

## 19. What belongs in the default deployment

Default:

- FastAPI backend;
- Preact frontend;
- SQLite;
- SQLite FTS5;
- source/observation/evidence tables;
- scheduler;
- RSS/Atom, webpage, JSON, sitemap, local-file connectors;
- source discovery;
- global metadata and language fields;
- OPML import/export;
- basic maps with configurable tiles;
- in-app alerts;
- PWA cache;
- backups and exports;
- CLI administration.

Optional profiles:

- SearXNG;
- GDELT;
- Common Crawl;
- Tika;
- Tesseract;
- whisper.cpp;
- FFmpeg;
- MapLibre tile server;
- ntfy;
- Matrix;
- OpenBao;
- OpenSearch;
- Postgres;
- object storage;
- local translation;
- local embeddings;
- STIX/TAXII/MISP/OpenCTI adapters.

## 20. What must not become mandatory

Do not make these mandatory:

- paid APIs;
- a cloud account;
- an external database;
- a vector database;
- an LLM;
- a translation API;
- a single search engine;
- a single news provider;
- US or European sources;
- English;
- SearXNG;
- OpenCTI;
- MISP;
- Aleph;
- SpiderFoot;
- Tika;
- FFmpeg;
- a GPU;
- a dedicated map server;
- a third-party notification service.

## 21. Recommended implementation order

### Batch 1 — Global data foundation

- Add source country, territory, language, script, region, source category, and coverage fields.
- Add observation language and geographic scope.
- Fix source lineage and syndicated-copy detection.
- Add SQLite FTS5.
- Add search API with language, region, source, and date filters.
- Add provenance records inspired by W3C PROV-DM.
- Add source-diversity metrics.

### Batch 2 — Discovery and global coverage

- Add multilingual query expansion.
- Add source candidate discovery.
- Add SearXNG connector.
- Add GDELT connector.
- Add Wikidata entity enrichment.
- Add Common Crawl historical lookup.
- Add transparent query and ranking explanations.

### Batch 3 — Scheduler and reliability

- Add persistent scheduling.
- Add retries and exponential backoff.
- Add collection locks.
- Add source health history.
- Add job inspection and manual retry.
- Add cleanup and retention policies.

### Batch 4 — Documents and media

- Add local file ingestion.
- Add Tika worker.
- Add Tesseract worker.
- Add yt-dlp metadata connector.
- Add whisper.cpp worker.
- Add FFmpeg worker for local/permitted media.
- Add timestamped transcript and OCR evidence.

### Batch 5 — Maps and public data

- Add MapLibre view.
- Add GeoJSON layer model.
- Add OSM geocoding with provider abstraction and cache.
- Add GDACS, USGS, NASA FIRMS, ReliefWeb and weather connectors.
- Add country/language coverage map.
- Add offline field map export.

### Batch 6 — Alerts and collaboration

- Add alert rules.
- Add in-app alert queue.
- Add Web Push.
- Add ntfy connector.
- Add optional Matrix connector.
- Add scheduled briefings and exports.

### Batch 7 — Identity and sensitive workflows

- Add local authentication.
- Add role model.
- Add encrypted secret storage.
- Add optional OpenBao backend.
- Add age-encrypted bundles.
- Build the separate whistleblowing subsystem only after threat modelling and security review.

### Batch 8 — Interoperability and scale

- Add STIX 2.1/TAXII import/export.
- Add MISP adapter.
- Add OpenCTI adapter.
- Add optional Postgres and OpenSearch profiles.
- Add object-storage profile.
- Add connector SDK and permission manifest.
- Add complete deployment qualification.


## 20. Deterministic research, evidence, and constrained-model architecture

Synoptic must treat deterministic research as the primary product path. ALICE/AIML, RiveScript, ChatScript, ELIZA, and finite-state dialogue systems are reference patterns for the rule and conversation layer, not replacements for Synoptic's evidence platform.

The research pipeline is:

```text
source
  -> raw observation
  -> normalized item
  -> item version
  -> evidence fragments
  -> deterministic entities, locations, dates, and numbers
  -> claims, clusters, relationships, and timelines
  -> research questions and reports
```

The current `items` table is a searchable derived record. The completed model must also preserve:

- raw observations;
- item versions;
- exact evidence fragments;
- source and copy lineage;
- claims;
- entities and locations;
- relationships;
- timeline events;
- research projects and questions;
- hypotheses;
- annotations;
- contradictions;
- reports and exports.

Every evidence-backed result must retain its source URL or local reference, publication and collection timestamps, exact text/table/page/slide/timestamp/image-region location where available, transformations applied, and whether it is directly observed, deterministically extracted, model-generated, user-entered, or unresolved.

### Deterministic conversation and command layer

Extend the rule/matching service into a deterministic command layer supporting:

- exact commands and aliases;
- keyword and concept groups;
- wildcards and regular expressions;
- topics, entities, locations, and date ranges;
- source, language, modality, and workspace filters;
- finite-state multi-step research workflows;
- session variables;
- explicit fallbacks;
- explainable rule matches.

Examples include:

- “Compare renewable energy in France and India.”
- “Show what changed in this workspace this week.”
- “Save this item as evidence for question three.”
- “Find contradictory claims about this company.”

The deterministic layer must execute basic commands without a model.

### Constrained small-model layer

AI remains optional. When enabled, a small local model may receive only a bounded evidence packet containing a user question, selected evidence, source metadata, calculated values, and known conflicts.

Permitted model tasks:

- structured field extraction;
- evidence classification;
- claim grouping;
- contradiction explanation;
- answering a question from supplied evidence;
- short cited synthesis;
- identifying unanswered questions.

The model must return structured output containing supporting evidence IDs, contradictory evidence IDs, uncertainty, inference status, and unanswered questions. It must not browse unrestricted material, invent sources, replace original evidence, silently discard contradictions, or make Synoptic unusable when disabled.

The deterministic path must provide search, filtering, comparison, aggregation, timelines, tables, evidence inspection, and exports without model inference.

### Global and multilingual coverage

Research must not be dominated by English-language or single-country sources. Source and observation records must track country, region, language, script, publisher type, source ownership, primary/secondary status, original/translated status, timezone, and geographic scope.

Synoptic must expose coverage gaps and source-lineage duplication. Translations and syndicated copies must not count as independent corroboration. Users must be able to inspect original and translated evidence side by side.

## 21. Voice command and spoken research mode

Synoptic should provide a voice interface for issuing commands and asking research questions.

Voice mode must have three levels:

1. **Push-to-talk command mode** — default, privacy-preserving, and usable with no always-on listener.
2. **Voice research mode** — transcribes a spoken research question, runs the same deterministic query pipeline as text, and reads or displays the cited result.
3. **Optional hands-free mode** — user-enabled only, with an explicit microphone indicator, pause control, local processing preference, and immediate disable control.

Speech input must be provider-neutral:

- browser or operating-system speech recognition when available;
- optional local `whisper.cpp` or equivalent worker;
- optional user-configured remote speech-to-text provider;
- typed-input fallback when speech is unavailable.

The transcript must be preserved as an input record and linked to the resulting command, query, evidence packet, and report. Original audio must be retained only when the user explicitly enables recording.

Voice commands must pass through the same deterministic rule engine as typed commands. They must support:

- create or select a workspace;
- add or discover a source;
- start ingestion;
- search and filter evidence;
- compare entities, countries, dates, or sources;
- save and annotate evidence;
- create research questions;
- build timelines;
- identify contradictions;
- generate or export a cited report;
- read the current result aloud.

Actions that delete data, publish material, transmit private content, change credentials, or trigger external side effects require explicit confirmation. Voice recognition errors must never silently perform destructive or sensitive actions.

Speech output is optional and must be provider-neutral:

- browser/system text-to-speech;
- optional local Piper or equivalent voice;
- optional user-configured remote provider;
- visible text and citations always remain available.

Voice mode must work without an LLM. Spoken commands are transcribed, normalized, matched, validated, and executed deterministically. A small model may be used only for bounded research synthesis after evidence selection.

Required voice audit data includes:

- transcript;
- recognized language;
- recognition provider;
- confidence where available;
- interpreted command;
- confirmation state;
- execution result;
- cited evidence;
- whether audio was stored or discarded.


## Final recommendation

Synoptic should become a global observation platform with a small local core and optional capability packs.

The core should be:

- multilingual-aware;
- source-diverse;
- evidence-preserving;
- searchable;
- offline-capable;
- geographically aware;
- free-first;
- inspectable;
- deployable on weak hardware.

The optional packs should add search engines, public-data providers, media processing, translation, maps, notifications, secret management, and interoperability without making any provider or country the default worldview.

The most important next technical work is not another feed connector. It is the global data foundation:

1. observation and provenance schema;
2. language/region/source metadata;
3. SQLite FTS5 search;
4. source lineage and deduplication;
5. transparent source-diversity and coverage metrics;
6. multilingual discovery.

Without that foundation, adding more providers only creates a larger, more opaque dashboard.


## God’s Eye View architectural findings integrated

The full God’s Eye View audit is now captured in [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).

The integration expands Synoptic’s plan in these areas:

1. registered source manifests and normalized provider snapshots;
2. typed deterministic tools with query/action separation;
3. workflow/run/artifact lifecycle management;
4. evidence, claims, entities, locations, contradictions, and provenance;
5. geospatial translation from unstructured material to verified spatial waypoints;
6. deterministic routing and reachability through OSRM/Valhalla-style adapters;
7. transport-neutral voice command sessions;
8. MCP as a canonical catalog adapter;
9. constrained evidence packets for optional small-model synthesis;
10. source licensing, privacy, security, provider budgets, and kill switches;
11. resource adaptation for local hardware;
12. layered deterministic and security testing.

These are architectural patterns, not a requirement to copy God’s Eye View’s Cesium renderer, datasets, visual identity, cloud realtime voice, or provider-specific code.


## War Monitor and strongest alternatives audit

This section records the implementation-level findings from auditing War Monitor, World Monitor, Seldon Vault, and Mappit. The objective is selective architectural borrowing. Synoptic must remain usable with inference disabled.

### Product separation

| Product | Deterministic value | Model-dependent value | Synoptic decision |
| --- | --- | --- | --- |
| War Monitor | Source ingestion, event records, geocoding, category/status fields, source links, timelines, spatial layers, alerts, dossiers | Event classification, severity scoring, summaries, conflict threading, predictions, voice analyst | Borrow the event/evidence/verification/timeline/geospatial structure. Keep classification and summaries optional. Never let a model create unsupported facts or severity. |
| World Monitor | Source registry, independent refreshes, REST/MCP/CLI/SDK surfaces, cached snapshots, health states, source attribution, country risk and infrastructure datasets | AI briefs, travel-risk drafts, enrichment and some scored indices | Borrow source manifests, provider health, structured API/MCP, cache tiers, attribution, and explicit source-dependent outputs. Treat scored indices as derived signals, not truth. |
| World Monitor GDELT mode | GDELT ingestion, geocoded event grouping, time windows, source-specific merging, raw event research | AI pattern interpretation and summaries | Borrow GDELT as one connector only. Preserve raw GDELT lineage and mark its media-derived signals as unverified until independently corroborated. |
| Seldon Vault | Public source collection, forecast archive, publication timestamps, source ratings, outcome records, Brier-score evaluation, source audit history | Multi-agent forecasts, Bayesian updates, skeptic/arbitration, causal narratives, long-horizon scenarios | Borrow forecast schemas, immutable publication snapshots, outcome evaluation, calibration metrics, and audit history. Keep forecasting outside the inference-free core and label it as optional analysis. |
| Mappit | User-created pins, collections, overlays, imported datasets, comments, moderation, map sharing, spatial extent, private/public controls | Any assistant answers or AI-assisted map interpretation | Borrow collaborative map artifacts, explicit visibility, moderation, import/export, and geospatial provenance. Do not copy its hosted privacy model into Synoptic without workspace authorization and retention controls. |

### Deterministic core requirements

Synoptic must implement these without an LLM:

1. registered source connectors with source-specific coverage, licence, retention, rate, and privacy policies;
2. raw observations and immutable observation versions;
3. event records with source links, timestamps, locations, categories, and verification state;
4. source-lineage graphs so syndicated copies and translations do not count as independent corroboration;
5. evidence fragments with exact URL, document position, timestamp, page, image region, or transcript interval;
6. configurable corroboration rules;
7. timelines and replay from stored observations;
8. geocoding with ambiguity and confidence preserved;
9. GeoJSON map artifacts and user-created annotations;
10. alerts and geofences based on deterministic predicates;
11. source health, freshness, partial-result, fallback, and failure states;
12. REST, CLI, and MCP access to the same canonical tools;
13. reproducible exports containing source, licence, retrieval time, transformation history, and uncertainty.

### Model boundary

Models may be enabled only after deterministic collection and evidence selection. A model may:

- classify a bounded evidence packet;
- propose event categories or entity links;
- draft a short cited summary;
- propose a research question;
- generate a forecast as a clearly labelled hypothesis;
- translate or normalize text when the original is retained.

A model may not:

- silently fetch unrestricted sources;
- replace raw evidence;
- turn repeated reporting into corroboration;
- assign authoritative severity;
- modify source records;
- publish, alert, delete, or export without deterministic policy checks;
- produce a route or safety conclusion without the routing and evidence engines;
- make Synoptic unusable when the model is disabled.

### Security and privacy controls

Adopt the following controls:

- fixed provider registry; never accept arbitrary upstream URLs;
- per-provider HTTPS, redirect, MIME, size, timeout, concurrency, and cache policy;
- server-only storage for credentials;
- authenticated workspace APIs for non-local deployments;
- explicit authorization interceptors on every tool and nested tool call;
- audit records for source access, exports, alerts, MCP calls, voice commands, and confirmations;
- consent and disclosure before external media, geocoding, routing, notifications, or cloud speech;
- approximate-location minimization for geofences and alerts;
- no default retention of raw voice audio;
- redaction of sensitive coordinates and personal data in exports;
- CSRF/origin protection and rate limits;
- provider kill switches and spend limits;
- source-specific data-subject removal/correction workflow;
- separate security boundary for sensitive submissions.

Same-site checks, an MCP key, or a public read-only endpoint are not authentication. Source failures must never be hidden by silently substituting another source.

### Licensing and data governance

Every connector and imported dataset needs a machine-readable licence record:

- provider and endpoint;
- licence/terms URL and review date;
- attribution text;
- raw-data redistribution status;
- derivative-data status;
- cache and retention limits;
- commercial-use restrictions;
- API-key requirements;
- privacy/contact restrictions;
- takedown/correction process;
- source kill switch.

Specific cautions:

- War Monitor's site descriptions do not establish that its implementation or datasets are reusable.
- World Monitor source code is AGPL-3.0-only; code reuse creates copyleft obligations. Its data sources retain their own provider terms, and the project distinguishes self-hosted credentials from hosted data access.
- GDELT is an open research data source, but Synoptic must preserve its own attribution and usage conditions and must not present GDELT-derived media signals as ground truth.
- Seldon Vault is described as proprietary; use its public API only under its terms and do not copy implementation or forecasts as if they were open source.
- Mappit content, user submissions, map layers, and API responses require separate terms review; hosted availability does not grant redistribution rights.
- Liveuamap may be used as a research reference or licensed connector only after its API/content terms are accepted; third-party social content remains governed by its original source terms.

### Geospatial integration

Borrow the following patterns:

- event-to-location extraction with explicit resolution status;
- point, line, polygon, corridor, and uncertainty geometry;
- source-backed coordinates and geocoder provenance;
- independent location mentions and conflict detection;
- time-valid geometry;
- deterministic GeoJSON artifacts;
- replayable timelines;
- geofences and alert predicates;
- OSRM/Valhalla-style routing behind a provider interface;
- reachability and affected-area analysis;
- map layers for sources, events, claims, and uncertainty.

A geocoded point is not a verified event. A route is not a safety conclusion. Synoptic must carry uncertainty and source coverage into every spatial result.

### Voice integration

Borrow the product pattern of a voice intelligence briefing, but implement it as a deterministic command surface first:

- push-to-talk;
- visible transcript;
- language and recognition-provider metadata;
- command grammar and aliases;
- explicit command preview;
- same tool catalog as text, API, and MCP;
- cancellation and stale-session protection;
- confirmation for exports, notifications, external requests, credential changes, and destructive operations;
- optional local whisper.cpp or browser/system speech recognition;
- optional text-to-speech;
- no default audio retention.

A spoken command must be stored as an input event linked to its normalized command, tool run, evidence, and output. Voice must work when all LLM features are disabled.

### MCP integration

Implement MCP as a thin adapter around Synoptic's canonical catalog. Expose:

- source health and coverage;
- observation search;
- evidence lookup;
- entity/location/timeline queries;
- provenance tracing;
- research workflow status;
- report export with permission checks;
- map artifact retrieval.

Use loopback-only MCP by default for local installs. Remote MCP requires authentication, workspace authorization, rate limits, audit logging, request-size limits, cancellation on disconnect, and explicit data-export permissions. Do not expose private evidence through a public read-only MCP endpoint.

### Resource and deployment profile

Default Synoptic must remain lightweight:

- FastAPI, Preact, SQLite, FTS5, scheduler, and deterministic connectors;
- lazy source activation;
- bounded queues and per-provider budgets;
- incremental ingestion;
- cache tiers with explicit freshness;
- low-bandwidth and offline modes;
- optional MapLibre/GeoJSON map layer;
- optional workers for OCR, transcription, translation, and routing.

Do not make Cesium, Redis, Postgres, OpenSearch, cloud speech, a GPU, an LLM, ACLED credentials, or a single commercial API mandatory. Add external services only as capability packs.

### Required roadmap work

1. Add source_manifests, source_lineage, observation_versions, evidence_fragments, event_records, verification_states, and forecast_records tables.
2. Add deterministic event categorization, severity rules, corroboration rules, timeline replay, geofence predicates, and correction workflows.
3. Add source-specific health/freshness/fallback envelopes and provider budgets.
4. Add canonical tool catalog with REST, CLI, voice, internal workflow, and MCP surfaces.
5. Add a research-run ledger preserving every source success, failure, fallback, transformation, and output artifact.
6. Add geospatial extraction, ambiguity handling, GeoJSON artifacts, OSRM/Valhalla adapters, and route/reachability uncertainty.
7. Add collaborative map artifacts with private/public workspace visibility and moderation.
8. Add optional forecast records with publication-time probability, horizon, methodology, source packet, outcome definition, resolution time, and Brier score; never mix forecasts with observed facts.
9. Add voice-session records and deterministic command execution.
10. Add security, privacy, licensing, resource, and negative-path tests for every connector and surface.


## AlternativeTo God’s Eye View alternatives: integrated findings

The complete audit of the six alternatives listed on the God’s Eye View AlternativeTo page is now part of the Synoptic roadmap:

- World Monitor: multi-domain source architecture, caching, APIs, MCP, alerts, and self-hosting;
- World Wide View: plugin manifests, permissions, typed event bus, and live geospatial streams;
- World Monitor GDELT: GDELT/media-signal aggregation, treated as technically ambiguous and not canonical World Monitor;
- War Monitor: event verification, source families, conflict threads, reconciliation, and alert thresholds;
- World News Pulse: lightweight GDELT snapshots, filters, rankings, tone, and direct source links;
- Mappit: durable place-time records, storylines, historical replay, map layers, user artifacts, and read-only MCP.

These findings are translated into deterministic Synoptic requirements: event/evidence records, source independence, verification transitions, historical replay, geospatial provenance, alert lifecycles, permissioned extensions, canonical API surfaces, and an optional isolated forecasting ledger. The detailed roadmap is [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).


## First-class forecasting requirement

The platform roadmap now treats forecasting as a core vertical after the evidence, event, source-independence, verification, and deterministic-indicator foundations.

Required forecasting capabilities include:

- incident, conflict, disruption, hazard, humanitarian, cyber, transport, and user-defined outcome forecasts;
- deterministic and optional model-assisted methods;
- forecast horizons and geographic scopes;
- evidence snapshots and counterevidence;
- probability history and update reasons;
- resolution criteria and outcomes;
- historical backtesting;
- Brier scoring and calibration;
- forecast reports, dashboards, API, MCP, alerts, and voice queries.

The detailed design is in the forecasting section of [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).


## Complete capability-inventory integration

The roadmap now treats Synoptic as five shared workflow modes—Follow, Research, Incident, Field, and Idea—over one evidence/provenance layer, with Forecasting as a first-class analytical vertical.

The integration also adds:

- full multimodal, repository, structured-data, social, live-stream, and local-file coverage;
- versioned observations and fine-grained evidence locators;
- source families, publisher relationships, event records, claims, contradictions, and reconciliation;
- offline field operations and humanitarian coordination;
- secure tip-line isolation;
- MISP/OpenCTI interoperability;
- route-aware geospatial analysis;
- deterministic alerts, historical replay, and forecast calibration;
- API, CLI, MCP, voice, and deployment parity;
- explicit boundaries against tactical targeting, intrusion, covert surveillance, and speculation-as-fact.

See [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md) for the complete scope and build order.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 19: PROFILE_ROADMAP.md

Original path: PROFILE_ROADMAP.md

BEGIN COMPLETE SOURCE COPY

# Synoptic Operational Profile Roadmap

Synoptic will support a large library of configurable operational profiles.

Profiles are templates, not separate products. Each profile can define:

- dashboard layout;
- source packs;
- terminology;
- alert types;
- map layers;
- workflows;
- permissions;
- report formats;
- retention policies;
- integrations;
- default filters;
- accessibility settings.

Users can select one profile, combine several profiles, or create a custom profile.

## Profile composition

A profile is made from reusable components:

- source pack;
- dashboard layout;
- workspace template;
- alert pack;
- map-layer pack;
- research workflow;
- report template;
- role and permission template;
- terminology pack;
- language pack;
- integration pack.

Example combinations:

- Humanitarian Convoy + Journalist + Conflict Researcher;
- Critical Infrastructure + Cybersecurity Intelligence + Emergency Management;
- Traveller + Family Safety + Local Community;
- Newsroom Editor + Fact Checker + Investigative Journalist;
- Disaster Response + Search and Rescue + Medical Response.

## Profile library

### Personal and community

- Personal Awareness — topics, local events, and global developments.
- Family Safety — emergency contacts, shelters, alerts, routes, and check-ins.
- Traveller — travel advisories, transport, border status, and hazards.
- Expatriate — home-country and host-country monitoring.
- Community Coordinator — local reports, needs, resources, and volunteers.
- Accessibility User — voice, captions, simplified layouts, and accessible alerts.
- Offline User — cached maps, delayed synchronisation, and low-bandwidth operation.

### Journalism and research

- Journalist — travel safety, sources, incidents, and evidence.
- Investigative Journalist — research projects, claims, documents, and timelines.
- Newsroom Editor — assignment management, verification, and publishing.
- OSINT Analyst — multi-source collection, entities, events, and provenance.
- Fact Checker — claims, contradictions, corrections, and source comparison.
- Academic Researcher — papers, datasets, citations, and research notes.
- Historical Researcher — archives, timelines, versions, and historical sources.
- Documentary Researcher — video, audio, images, interviews, and media evidence.
- Election Observer — public events, election information, incidents, and verification.
- Human Rights Monitor — public documentation, incidents, testimony, and evidence chains.
- Whistleblowing Recipient — secure submissions, source communication, and case review.

### Humanitarian and emergency response

- Humanitarian Organisation — aid delivery, needs, shelters, and affected populations.
- Humanitarian Convoy — movement safety, roads, hazards, check-ins, and services.
- Disaster Response Team — damage, warnings, maps, resources, and coordination.
- Search and Rescue — incident locations, access routes, weather, and team coordination.
- Emergency Management — common operating picture, alerts, resources, and agencies.
- Civil Protection — public warnings, evacuation, infrastructure, and local response.
- Medical Response — hospitals, clinics, supplies, access, and health incidents.
- Public Health Team — outbreaks, health advisories, capacity, and public information.
- Fire and Rescue — fire, smoke, weather, access routes, and affected infrastructure.
- Shelter Coordinator — capacity, supplies, arrivals, and service status.
- Volunteer Coordinator — volunteers, tasks, supplies, and local needs.
- Missing Persons Coordinator — public reports, case records, locations, and follow-up.

### Public safety and government

- Police Public Safety — public incidents, emergencies, road safety, and coordination.
- Emergency Communications — alerts, public messages, and information verification.
- Local Government — public services, infrastructure, events, and community reports.
- Border and Transport Authority — crossings, roads, ports, airports, and disruptions.
- Diplomatic Mission — regional risk, citizen support, travel status, and alerts.
- Consular Assistance — citizens abroad, crisis updates, and assistance coordination.
- Public Event Safety — crowds, transport, weather, incidents, and emergency services.
- Campus Safety — university incidents, alerts, facilities, and student support.
- Prison and Detention Oversight — public incidents, inspections, health, and accountability.

### Security and risk

- Defence Situational Awareness — strategic public-source conflict and regional monitoring.
- Conflict Researcher — actors, incidents, timelines, humanitarian impact, and sources.
- Corporate Security — travel, facilities, incidents, and regional risk.
- Executive Protection Support — public events, travel advisories, and infrastructure.
- Risk Intelligence Team — country, regional, political, and operational risk.
- Business Continuity — disruptions, suppliers, facilities, and recovery.
- Supply Chain Risk — ports, roads, borders, suppliers, weather, and incidents.
- Insurance and Catastrophe Analysis — public damage, disasters, claims context, and timelines.
- Critical Infrastructure Operator — power, water, telecoms, transport, and public disruptions.
- Cybersecurity Intelligence — public advisories, vulnerabilities, repositories, and threat reporting.

### Specialist information

- Energy and Utilities — supply, outages, markets, and infrastructure.
- Maritime Operations — ports, shipping, weather, incidents, and navigation notices.
- Aviation Operations — airports, airspace notices, weather, and disruptions.
- Climate and Environment — weather, climate, fires, floods, pollution, and ecosystems.
- Agriculture and Food Security — weather, crops, logistics, disease, and markets.
- Technology and AI — research, releases, companies, papers, and ecosystem changes.
- Open-Source Software — repositories, releases, issues, dependencies, and vulnerabilities.
- Financial and Market Research — companies, markets, filings, macro events, and analysis.
- Real Estate and Urban Planning — planning, construction, transport, zoning, and development.
- Education and Policy — research, legislation, institutions, and public debate.
- Arts, Culture, and Media — events, creators, releases, criticism, and trends.

## Roadmap phases

### Phase 1 — Profile framework

- define the profile schema;
- define profile composition;
- create profile metadata;
- create source-pack references;
- create dashboard-layout references;
- create alert-pack references;
- create map-layer references;
- create workflow references;
- create report-template references;
- support custom profiles;
- support profile combinations;
- support import and export.

### Phase 2 — Core profiles

Implement the first complete profiles:

- Personal Awareness;
- Traveller;
- Journalist;
- OSINT Analyst;
- Researcher;
- Humanitarian Organisation;
- Emergency Management;
- Conflict Researcher;
- Critical Infrastructure;
- Cybersecurity Intelligence.

Each profile must be functional end to end, not just a label.

### Phase 3 — Field and emergency profiles

- Humanitarian Convoy;
- Disaster Response Team;
- Search and Rescue;
- Civil Protection;
- Medical Response;
- Public Health Team;
- Fire and Rescue;
- Shelter Coordinator;
- Volunteer Coordinator;
- Missing Persons Coordinator;
- Community Coordinator;
- Offline User.

### Phase 4 — Journalism and public-interest profiles

- Investigative Journalist;
- Newsroom Editor;
- Fact Checker;
- Documentary Researcher;
- Historical Researcher;
- Election Observer;
- Human Rights Monitor;
- Whistleblowing Recipient;
- Emergency Communications.

### Phase 5 — Government and public-safety profiles

- Police Public Safety;
- Local Government;
- Border and Transport Authority;
- Diplomatic Mission;
- Consular Assistance;
- Public Event Safety;
- Campus Safety;
- Prison and Detention Oversight.

These profiles should focus on public information, emergency coordination, accountability, and evidence management.

### Phase 6 — Business and infrastructure profiles

- Corporate Security;
- Executive Protection Support;
- Risk Intelligence Team;
- Business Continuity;
- Supply Chain Risk;
- Insurance and Catastrophe Analysis;
- Critical Infrastructure Operator;
- Energy and Utilities;
- Maritime Operations;
- Aviation Operations.

### Phase 7 — Specialist profiles

- Climate and Environment;
- Agriculture and Food Security;
- Technology and AI;
- Open-Source Software;
- Financial and Market Research;
- Real Estate and Urban Planning;
- Education and Policy;
- Arts, Culture, and Media.

### Phase 8 — Profile marketplace and community packs

- publish profile packs;
- publish source packs;
- publish dashboard layouts;
- publish alert packs;
- publish map-layer packs;
- publish report templates;
- version packs;
- sign packs;
- inspect permissions;
- display paid-provider requirements;
- allow ratings and reviews;
- support organisation-private packs;
- support community-maintained packs.

## Profile acceptance criteria

A profile is complete only when it has:

- a defined user and use case;
- relevant source defaults;
- relevant dashboard layout;
- relevant alerts;
- relevant map layers;
- relevant terminology;
- relevant workflows;
- relevant report templates;
- permissions and privacy settings;
- accessibility settings;
- documentation;
- test data;
- acceptance tests;
- import/export support;
- a clear list of limitations.

A profile must not be considered complete merely because it appears in a selector.

## User control

Users can:

- change profiles;
- combine profiles;
- create custom profiles;
- edit source packs;
- remove default sources;
- change alert rules;
- change dashboards;
- change map layers;
- change terminology;
- change language;
- disable automation;
- export the profile;
- share the profile;
- reset to defaults.

Profiles are starting points, not restrictions on what users may research.

## Profile roadmap completion

The profile roadmap is complete when Synoptic can support:

- general personal awareness;
- travel and family safety;
- journalism and research;
- OSINT and fact checking;
- humanitarian and disaster response;
- emergency management;
- public-safety coordination;
- infrastructure and business risk;
- specialist fields;
- secure whistleblowing;
- custom user-defined operating profiles;
- profile combinations;
- community and organisation profile packs.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 20: README.md

Original path: README.md

BEGIN COMPLETE SOURCE COPY

# Synoptic

> **See what matters.**

Synoptic is a free-first, user-configurable information aggregation, monitoring, and research workspace.

It is designed for people who want to follow or investigate anything:

- a technical field;
- a scientific idea;
- a company or market;
- a software project;
- a local area;
- a public issue;
- an incident;
- a product;
- a person or organisation;
- a research question;
- a hobby;
- a personal project;
- or any combination of subjects.

Synoptic is not a fixed news dashboard, a conflict dashboard, or a single-purpose intelligence product. The user defines the subject, scope, sources, rules, dashboard, and workflow.

---

## What Synoptic does

Synoptic gathers information from sources selected by the user, normalises it, removes duplicates, detects relevant changes, preserves evidence, and makes the result searchable and understandable.

The platform is intended to help answer:

- What is new?
- What changed?
- What matters?
- Which sources are reporting it?
- Are sources corroborating or contradicting each other?
- What evidence supports this conclusion?
- What questions remain unanswered?
- What should I investigate next?

Synoptic combines continuous monitoring with deliberate research.

### Follow mode

Follow mode watches a subject over time.

Examples:

- follow a technology;
- follow a scientific field;
- follow a company and its competitors;
- follow a software project;
- follow a local development;
- follow an incident;
- follow a policy proposal;
- follow a person, organisation, product, or place;
- follow an idea as it spreads and changes.

### Research mode

Research mode is an active investigation workspace.

It helps users:

- define research questions;
- collect material;
- search across sources;
- save and annotate evidence;
- build timelines;
- map entities and relationships;
- compare sources;
- identify contradictions;
- track hypotheses;
- record unanswered questions;
- produce cited briefings and reports.

### Incident mode

Incident mode is a template for events that unfold over time. It can be used for security incidents, product failures, transport disruptions, natural events, legal or regulatory developments, public controversies, business crises, local events, or any user-defined incident.

### Field mode

Field mode is for broad, long-running areas such as cybersecurity, climate, robotics, energy, medicine, education, economics, public policy, software engineering, or any field the user defines.

### Idea mode

Idea mode follows the development of a concept, proposal, theory, technique, standard, argument, product idea, or cultural or political idea.

---

## Any source, any modality

Synoptic is not an RSS reader with extra buttons. RSS is only one connector.

The source system is designed to support any source that provides information over time or on demand.

### Text and web

- RSS and Atom;
- JSON feeds;
- websites and blogs;
- sitemaps;
- press-release pages;
- documentation;
- public forums;
- newsletters;
- email;
- user-pasted URLs;
- webpage change monitors.

### Video

- YouTube channels, playlists, and videos;
- Vimeo and other public video platforms;
- public video feeds;
- livestream metadata;
- recorded meetings and presentations;
- public archives;
- user-uploaded videos;
- local video folders;
- explicitly configured network streams.

Video processing can include metadata, captions, local speech-to-text, timestamped transcript segments, keyframe extraction, OCR, scene detection, entity extraction, and links to evidence at the relevant timestamp.

Synoptic does not need to download and redistribute every video. It can work with public metadata, permitted captions, local files, user-provided material, and timestamped links to the original source.

### Audio

- podcasts;
- radio and public audio feeds;
- recorded meetings;
- local audio files;
- public livestream audio;
- YouTube audio;
- user-provided recordings.

Audio can be transcribed, segmented by timestamp, indexed, searched, and linked back to the original recording.

### Images

- image pages;
- galleries;
- public image feeds;
- screenshots;
- scanned documents;
- uploaded images;
- local folders.

Image processing can include OCR, captions, EXIF metadata, perceptual hashes, visual similarity, detected entities, detected locations, and links to relevant image regions.

### Documents and files

- PDF;
- Markdown;
- plain text;
- Word and OpenDocument documents;
- spreadsheets;
- presentations;
- archives;
- local folders;
- exported chats;
- research notes.

The original file, extracted text, page/slide/sheet location, metadata, and derived analysis remain linked.

### Structured and machine sources

- REST and GraphQL APIs;
- JSON and XML;
- CSV and spreadsheet feeds;
- public datasets;
- databases;
- Git repositories;
- GitHub, GitLab, and other forge events;
- webhooks;
- calendars;
- task systems;
- observability systems;
- custom scripts.

### Social and federated sources

Where access is permitted and technically available:

- Mastodon;
- Bluesky;
- Reddit;
- public Telegram channels;
- public Facebook pages;
- ActivityPub;
- community websites;
- other platforms through official APIs or user-provided credentials.

### Human-provided sources

- bookmarks;
- pasted URLs;
- uploaded files;
- notes;
- manually entered events;
- saved emails;
- custom source definitions;
- user-created webhooks.

---

## Free-first by design

Synoptic must be fully useful without paid data subscriptions or mandatory API keys.

The free baseline should support public feeds and webpages, sitemaps, public video metadata, permitted captions, local media and document files, local speech-to-text and OCR where available, public repositories, public datasets, manual URLs and uploads, webhooks, deterministic matching, local storage, exports, and scheduled collection.

Paid providers are optional extensions. Users may add their own keys for commercial search, commercial news databases, market data, social APIs, hosted LLMs, embeddings, translation, speech-to-text, OCR, vision, geocoding, maps, specialist data, and collaboration tools.

A paid provider may improve coverage or convenience, but Synoptic must remain operational when every paid provider is disabled.

Free software does not mean every source is free to copy. Synoptic must respect source terms, rate limits, robots rules where applicable, attribution, licensing, privacy, and deletion requirements. When full-text storage is not permitted, it should store permitted metadata, evidence links, and user-controlled local references instead.

---

## Evidence and provenance

Synoptic must preserve a path from every result back to its source.

Evidence may point to a URL, feed entry, webpage version, video timestamp, audio timestamp, PDF page, presentation slide, spreadsheet range, image region, API record, repository commit or issue, or local file location.

Every derived result should identify:

- where it came from;
- when it was published;
- when Synoptic collected it;
- what transformation was applied;
- why it matched the workspace;
- whether other sources support or contradict it;
- whether it is directly observed or inferred.

AI-generated text must never replace the original evidence.

Synoptic should distinguish between source text, deterministic extraction, model-generated summary, model-generated inference, user-entered notes, and unresolved uncertainty.

---

## Core workflow

1. Create a workspace.
2. Choose a blank workspace or a template.
3. Define the subject and scope.
4. Add topics, entities, locations, questions, and rules.
5. Discover and add sources.
6. Collect text, video, audio, documents, images, APIs, and other material.
7. Normalise and index the observations.
8. Deduplicate and cluster related material.
9. Review the evidence stream.
10. Save relevant items.
11. Annotate and connect evidence to claims.
12. Build a timeline or entity map.
13. Track changes and unanswered questions.
14. Create alerts or recurring briefings.
15. Export a cited report or research package.
16. Keep the workspace live for continued monitoring.

Users should never need to collect the same source twice because they switched between following and researching.

---

## Dashboard direction

The dashboard should be configurable rather than editorially fixed.

Possible panels include latest activity, what changed, important items, unread items, source health, topic activity, entity activity, timelines, evidence inboxes, research questions, claims and citations, contradictions, saved searches, open tasks, alerts, reports, notes, geographic views, video and audio segments, document excerpts, and API record changes.

Users should be able to add, remove, resize, rearrange, and save panels into multiple workspace-specific layouts. They should be able to filter by modality, source, topic, entity, location, priority, and date.

A technology workspace, a local-area workspace, and an incident workspace should be able to look different while using the same evidence model.

---

## Source architecture

Each connector should implement a common source contract:

- source identity;
- source type;
- modality;
- configuration;
- authentication method;
- fetch or subscription operation;
- rate-limit behavior;
- last successful observation;
- failure status;
- raw observation storage;
- normalised item output;
- provenance;
- deletion and update behavior;
- licensing and access notes;
- health metrics.

A connector may produce multiple normalised items. One video can produce metadata, transcript segments, keyframes, and events. One PDF can produce pages, tables, figures, and text sections. One API response can produce hundreds of records. One live stream can produce time-windowed observations.

---

## Processing pipeline

~~~text
Source discovery
      ↓
Connector or fetcher
      ↓
Raw response cache
      ↓
Parser and extractor
      ↓
Normalisation
      ↓
Deduplication and clustering
      ↓
Topic, entity, and rule matching
      ↓
Relevance ranking
      ↓
Evidence-linked observation
      ↓
Search, dashboard, alerts, reports, and exports
~~~

The pipeline should be modular and observable. A failed source must not stop all other sources from being processed.

---

## Current implementation

The repository currently contains the first backend foundation.

Implemented:

- FastAPI backend;
- SQLite persistence;
- workspace creation and listing;
- RSS/Atom source registration;
- public webpage source registration;
- RSS ingestion;
- webpage extraction;
- topic matching;
- deterministic deduplication;
- source health tracking;
- per-source ingestion errors;
- ingestion run history;
- item filtering;
- JSON workspace export;
- Docker deployment;
- Docker Compose deployment;
- initial API tests.

The implementation is intentionally backend-first. The full configurable dashboard is planned after the ingestion and research foundations are expanded.

### Current API endpoints

- GET /health
- POST /api/workspaces
- GET /api/workspaces
- POST /api/workspaces/{workspace_id}/sources
- GET /api/workspaces/{workspace_id}/sources
- GET /api/workspaces/{workspace_id}/sources/health
- POST /api/workspaces/{workspace_id}/ingest
- GET /api/workspaces/{workspace_id}/ingestion-runs
- GET /api/workspaces/{workspace_id}/items
- GET /api/workspaces/{workspace_id}/export

### Example: create a workspace

~~~bash
curl -X POST http://127.0.0.1:8000/api/workspaces \\
  -H 'Content-Type: application/json' \\
  -d '{
    "name": "Open source security",
    "description": "Track security developments and research",
    "topics": ["security", "vulnerability", "python"]
  }'
~~~

### Example: add an RSS source

~~~bash
curl -X POST http://127.0.0.1:8000/api/workspaces/1/sources \\
  -H 'Content-Type: application/json' \\
  -d '{
    "name": "Example security feed",
    "url": "https://example.com/feed.xml",
    "kind": "rss"
  }'
~~~

### Example: add a webpage source

~~~bash
curl -X POST http://127.0.0.1:8000/api/workspaces/1/sources \\
  -H 'Content-Type: application/json' \\
  -d '{
    "name": "Example project page",
    "url": "https://example.com/project",
    "kind": "webpage"
  }'
~~~

### Example: run ingestion

~~~bash
curl -X POST http://127.0.0.1:8000/api/workspaces/1/ingest
~~~

### Example: search collected items

~~~bash
curl 'http://127.0.0.1:8000/api/workspaces/1/items?q=python&topic=security'
~~~

---

## Technology direction

### Backend

- Python;
- FastAPI;
- Pydantic;
- SQLite for local and single-user deployments;
- PostgreSQL for larger multi-user deployments;
- asynchronous HTTP clients;
- background jobs and scheduling;
- REST API;
- WebSocket or Server-Sent Events for live updates.

### Frontend

- TypeScript;
- React;
- responsive web application;
- accessible component system;
- progressive web application support;
- Tauri desktop packaging;
- optional mobile wrapper or later native clients.

### Deployment

- local desktop;
- Linux headless server;
- Docker;
- Docker Compose;
- VPS;
- home server;
- NAS;
- browser access from phones and tablets;
- Windows, macOS, and Linux desktop packages.

The web application is the primary interface so a headless server is a first-class deployment target rather than an afterthought.

### Architecture principles

- connectors are isolated from core processing;
- ingestion is idempotent;
- source failures are visible and recoverable;
- jobs are retryable and observable;
- credentials are separated from user data;
- every derived result has provenance;
- API and UI use the same application services;
- no hidden provider calls inside UI components;
- deterministic functionality remains available when AI is disabled;
- free connectors are production features, not demos;
- a modular monolith is preferred until splitting services is justified.

---

## Planned data model

Core entities:

- User;
- Workspace;
- WorkspaceMember;
- Follow;
- ResearchProject;
- Incident;
- ResearchQuestion;
- Topic;
- Entity;
- Location;
- Source;
- SourceGroup;
- Connector;
- FetchJob;
- RawObservation;
- NormalisedItem;
- ItemVersion;
- Evidence;
- Cluster;
- Claim;
- Annotation;
- Hypothesis;
- Relationship;
- TimelineEvent;
- Rule;
- Filter;
- Dashboard;
- Widget;
- Alert;
- Notification;
- Task;
- Report;
- Export;
- ProviderCredential;
- AuditEvent.

The system must preserve historical versions and the relationship between every summary, claim, or report and the exact records it used.

---

## Security and privacy

Requirements include encrypted secret storage, secure authentication, workspace permissions, CSRF and injection protection, SSRF protection for URL fetching, outbound request restrictions, HTML sanitisation, file upload validation, rate limits, audit logs, safe webhook handling, configurable retention, encrypted backups where configured, no secrets in logs, no credentials in client bundles, no telemetry by default, explicit opt-in diagnostics, and complete data export and deletion.

Private sources and private workspaces must remain private.

---

## Export and interoperability

Users must be able to export their work as JSON, CSV, Markdown, HTML, PDF, RSS, Atom, OPML, database backups, workspace configuration, and source/evidence bundles.

Potential integrations include GitHub, GitLab, email, calendars, task managers, Obsidian, Notion, Matrix, Slack, Discord, generic webhooks, local command-line tools, and user-created scripts.

Integrations remain optional and must not create platform lock-in.

---


### Deterministic research and voice mode

Synoptic's research path is evidence-first and deterministic by default. It should use rule-based matching, finite-state workflows, exact search, structured extraction, source lineage, claims, evidence fragments, timelines, contradictions, and transparent aggregation before any AI is invoked.

A small local model may optionally investigate a bounded evidence packet and produce a cited synthesis. It must never replace the original evidence, invent sources, discard contradictions, or make Synoptic unusable when disabled.

Users should also be able to use Synoptic by voice:

- push-to-talk commands;
- spoken research questions;
- optional hands-free mode;
- browser/system speech recognition;
- optional local whisper.cpp transcription;
- optional remote speech providers;
- visible transcripts and citations;
- optional text-to-speech;
- explicit confirmation for destructive or external actions.

Voice input must use the same deterministic command layer as typed input. The voice feature is an interface to Synoptic's research and evidence system, not a separate AI assistant.

## Roadmap

### Phase 1 — Repository and backend foundation

- establish project structure;
- define connector contract;
- define source and observation models;
- create database migrations;
- implement API foundation;
- add Docker development environment;
- add CI.

### Phase 2 — Free ingestion

- RSS and Atom;
- webpage monitoring;
- sitemap discovery;
- page-change tracking;
- manual URL import;
- source registry;
- scheduler;
- retries;
- rate limits;
- source health;
- ingestion history.

### Phase 3 — Processing pipeline

- extraction;
- normalisation;
- canonical URLs;
- content hashes;
- deduplication;
- clustering;
- rule engine;
- relevance scoring;
- entity extraction;
- location extraction;
- timelines.

### Phase 4 — Research and following

- follow configurations;
- research projects;
- incident templates;
- field templates;
- idea tracking;
- research questions;
- evidence inbox;
- annotations;
- claims;
- contradictions;
- tasks;
- reports.

### Phase 5 — Media and document sources

- PDF and document ingestion;
- local folders;
- image metadata and OCR;
- audio metadata and transcription;
- video metadata and captions;
- timestamped evidence;
- keyframe extraction;
- local speech-to-text;
- local vision and OCR.

### Phase 6 — User interface

- responsive web shell;
- source manager;
- workspace selector;
- activity stream;
- item detail view;
- evidence view;
- dashboard builder;
- saved layouts;
- timeline view;
- entity and relationship views;
- research workspace;
- responsive phone and tablet layouts.

### Phase 7 — Optional providers and integrations

- local model support;
- bring-your-own LLM keys;
- embeddings;
- translation;
- GitHub and GitLab;
- email and newsletters;
- social and federated connectors;
- webhooks;
- commercial providers;
- provider usage and cost tracking.

### Phase 8 — Scale and release

- PostgreSQL;
- multi-user workspaces;
- authentication and permissions;
- background worker scaling;
- backups and restore;
- desktop packages;
- mobile and PWA improvements;
- accessibility audit;
- security review;
- connector compliance documentation;
- signed releases;
- public documentation.

---

## Success criteria

Synoptic is successful when a new user can:

- install it without paying for data;
- create a custom workspace in minutes;
- follow or research any subject;
- add free sources;
- combine text, video, audio, images, documents, APIs, and repositories;
- receive useful updates;
- understand why every item was included;
- inspect the original evidence;
- track changes over time;
- identify corroboration and contradictions;
- create a cited briefing;
- export their work;
- run it locally or on a headless server;
- add paid providers only when they choose;
- continue using the platform if all paid providers are disabled.

---

## Design principles

1. The user defines the subject and scope.
2. Free functionality must be real, not a trial.
3. Paid providers are optional accelerators.
4. Every important result needs evidence.
5. Source failures must be visible and recoverable.
6. The platform must work without a hosted control plane.
7. No hidden data lock-in.
8. No fixed conflict-news identity.
9. No invented certainty.
10. Follow mode and research mode share one evidence base.
11. Any modality can be combined in one workspace.
12. Local and headless deployments are first-class.
13. AI must remain optional.
14. The interface should expose information, not bury it under decoration.
15. Synoptic should help users understand change, not merely collect links.

---

## Documentation

- [BRAINSTORMING.md](BRAINSTORMING.md) — complete product concept, competitive direction, architecture, and roadmap.
- [SOURCE_MODEL.md](SOURCE_MODEL.md) — modality-neutral source model, including video, audio, images, documents, APIs, and live sources.
- [RESEARCH_AND_TRACKING.md](RESEARCH_AND_TRACKING.md) — follow mode, research mode, incident mode, field mode, idea mode, evidence, and research workflows.

---

## Local development

### Requirements

- Python 3.11 or newer;
- pip;
- Docker and Docker Compose for container deployment.

### Run locally

~~~bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[test]"
uvicorn app.main:app --reload
~~~

Open the API documentation at:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/redoc

Run tests:

~~~bash
pytest
~~~

### Run with Docker

~~~bash
docker compose up --build
~~~

The SQLite database is stored in the synoptic-data Docker volume.

### Configuration

The current backend supports:

~~~bash
SYNOPTIC_DATABASE=/path/to/synoptic.db
~~~

Provider credentials will be added through secure configuration rather than committed files or frontend code.

---

## Project status

Synoptic is in early implementation.

The backend foundation is functional. The source model and research model are defined. The next development work is to expand the ingestion and evidence layer before building the full configurable dashboard.

The project is deliberately being built from the underlying source and evidence system outward:

1. sources;
2. ingestion;
3. normalisation;
4. evidence;
5. research and following;
6. alerts and exports;
7. dashboard;
8. desktop, mobile, and hosted deployment.

The goal is a durable, inspectable, free-first information system—not a demo feed and not a dashboard made of disconnected widgets.


## Additional capability specification

- [CAPABILITIES_AND_PRODUCT_PILLARS.md](CAPABILITIES_AND_PRODUCT_PILLARS.md) — knowledge graph, event detection, verification, automation, collaboration, publishing, offline operation, plugins, personal sources, local AI, source quality, profiles, and public/private publishing.
- [DISCOVERY_AND_FIRST_RUN.md](DISCOVERY_AND_FIRST_RUN.md) — automatic source discovery and the World Now first-run experience.
- [LIVE_STREAMING.md](LIVE_STREAMING.md) — generic live streaming from any authorised provider.
- [ACCESS_RESILIENCE.md](ACCESS_RESILIENCE.md) — alternate routes, remote collectors, and censorship resilience.
- [WHISTLEBLOWING.md](WHISTLEBLOWING.md) — secure whistleblowing and tip-line mode.

- [PLATFORM_COMPLETION_SPEC.md](PLATFORM_COMPLETION_SPEC.md) — universal search, multilingual support, geospatial and time-series analysis, APIs, mobile capture, governance, observability, recovery, accessibility, abuse prevention, packaging, and completion order.

- [OSINT_CAPABILITIES.md](OSINT_CAPABILITIES.md) — public-source collection, entity research, infrastructure OSINT, geospatial and media analysis, verification, timelines, and OSINT case management.

- [NON_CENSORSHIP_AND_USER_CONTROL.md](NON_CENSORSHIP_AND_USER_CONTROL.md) — unrestricted user-defined research scope, transparent ranking, source availability, and user-controlled filtering.

- [PROFILE_ROADMAP.md](PROFILE_ROADMAP.md) — the complete operational profile library, profile combinations, and staged rollout roadmap.


## Dashboard development

For the current laptop test build, use [LAPTOP_TESTING.md](LAPTOP_TESTING.md). It documents the verified source-run path and makes clear that this is a development/test build rather than a signed desktop installer.

The dashboard is a lightweight Preact/Vite application with three switchable workspace tabs:

- Command Center;
- Research Desk;
- Modular World View.

Run it locally:

~~~bash
cd frontend
npm install
npm run dev
~~~

The dashboard automatically assesses the browser and connection using available signals such as online state, connection quality, data-saver preference, device memory, CPU count, and viewport size. It reduces media and refresh traffic when resources are constrained and supports an offline shell through PWA caching.

The production Docker image builds and serves the dashboard together with the FastAPI backend.

### Linux desktop package

The repository includes a Debian package build for the Synoptic GUI. It bundles
the production dashboard and Python runtime dependencies, so a normal user does
not need to create a virtual environment, install npm packages, or run pip.

Build the installer from the repository:

~~~bash
./packaging/deb/build-deb.sh
~~~

Install and launch it:

~~~bash
sudo apt install ./synoptic_0.1.0_all.deb
synoptic
~~~

Synoptic stores its local SQLite database under
`~/.local/share/synoptic/synoptic.db`. The launcher starts the same local API
used by the headless deployment and opens the bundled GUI in an application
window when Chromium or Google Chrome is available, otherwise in the default
browser. The exact GUI target is documented in
[docs/design/SYNOPTIC_UI_REFERENCE.md](docs/design/SYNOPTIC_UI_REFERENCE.md).


## God’s Eye View integration roadmap

The complete architectural integration plan derived from the live God’s Eye View repository is documented in [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).

It covers:

- source/provider manifests and normalized snapshots;
- evidence, claims, entities, locations, and provenance;
- typed tools and workflow runs;
- geospatial extraction, verification, routing, and reachability;
- deterministic voice commands and optional speech adapters;
- MCP/API integration;
- bounded small-model research;
- security, privacy, licensing, resource adaptation, testing, and phased delivery.

God’s Eye View is used as an architectural reference. Synoptic remains deterministic and usable with model inference disabled.


### AlternativeTo six-product integration

The God’s Eye View integration roadmap now includes the complete audit of all six alternatives listed on AlternativeTo: World Monitor, World Wide View, World Monitor GDELT, War Monitor, World News Pulse, and Mappit.

The expansion covers deterministic event intelligence, source-family deduplication, verification states, reconciliation, place-time research, historical replay, geospatial provenance, alert lifecycles, permissioned plugins, GDELT media signals, MCP/API parity, collaboration, and an optional isolated forecasting ledger.

See [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).

 
Forecasting is now a first-class roadmap capability. Synoptic will support transparent forecasts of future incidents, conflicts, disruptions, hazards, and other measurable outcomes using historical and live evidence. The deterministic forecasting path comes first; model-assisted forecasts remain optional, bounded, validated, and clearly separated from observed facts.


The Synoptic roadmap now covers the complete five-mode platform: Follow, Research, Incident, Field, and Idea, with shared evidence, provenance, geospatial, alerting, forecasting, offline, humanitarian, secure-submission, API, MCP, CLI, and voice capabilities.

Full details are in [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).

## Authoritative roadmap

The single source of truth for implementation order and completion status is [ROADMAP.md](ROADMAP.md).

END COMPLETE SOURCE COPY

---

## Consolidated source document 21: RESEARCH_AND_TRACKING.md

Original path: RESEARCH_AND_TRACKING.md

BEGIN COMPLETE SOURCE COPY

# Synoptic Research and Following Model

Synoptic must support both:

- **Following** something over time; and
- **Researching** something deliberately.

These are related but different workflows and should not be forced into one generic feed.

## 1. Follow mode

Follow mode is continuous monitoring.

A user can follow:

- a field;
- an idea;
- a person;
- an organisation;
- a product;
- a technology;
- a place;
- a market;
- a project;
- an incident;
- an event;
- a question;
- a set of sources;
- any combination of these.

A follow configuration contains:

- name;
- description;
- scope;
- tracked topics;
- tracked entities;
- locations;
- keywords and phrases;
- inclusion rules;
- exclusion rules;
- source groups;
- languages;
- update frequency;
- priority;
- alert policy;
- retention policy;
- dashboard view;
- notes.

Follow mode continuously collects new observations, detects changes, updates timelines, and alerts the user when configured conditions are met.

Examples:

- Follow the development of a technology.
- Follow a specific company and its competitors.
- Follow an incident as it develops.
- Follow a scientific field.
- Follow a local construction project.
- Follow an idea across articles, videos, papers, podcasts, and social sources.

## 2. Research mode

Research mode is an active investigation workspace.

It should help the user:

- define a research question;
- collect material from multiple modalities;
- search the collected evidence;
- save relevant items;
- annotate text, images, documents, audio, and video;
- create claims and supporting evidence;
- compare sources;
- identify contradictions;
- build a timeline;
- map entities and relationships;
- track unanswered questions;
- record hypotheses;
- separate facts from interpretations;
- create a briefing or report;
- share or export the result.

Research mode must never hide the original evidence behind an AI-generated answer.

## 3. Incident mode

Incident mode is a specialised research/following workspace for something that unfolds over time.

An incident could be:

- a security event;
- a product failure;
- a transport disruption;
- a natural event;
- a public controversy;
- a legal or regulatory development;
- a business crisis;
- a local event;
- any user-defined occurrence.

Incident mode should provide:

- start and end time;
- incident status;
- event timeline;
- first report;
- source chronology;
- corroboration;
- conflicting claims;
- affected entities and locations;
- current assessment;
- evidence attachments;
- open questions;
- change notifications;
- post-incident summary.

Incident mode must not define Synoptic's identity. It is one reusable workspace template.

## 4. Field mode

Field mode is for broad, long-running areas of interest:

- cybersecurity;
- climate;
- robotics;
- energy;
- medicine;
- education;
- economics;
- public policy;
- a technical discipline;
- any field the user defines.

Field mode should combine:

- source discovery;
- topic maps;
- entity tracking;
- new research;
- important developments;
- trend changes;
- recurring briefings;
- key sources;
- terminology;
- open questions;
- historical context.

The user controls the scope. Synoptic must not assume that every field is news-driven.

## 5. Idea mode

Idea mode follows the evolution of a concept, argument, proposal, standard, technique, or cultural idea.

It should support:

- alternative terminology;
- related concepts;
- origin and first appearance;
- people and organisations associated with it;
- supporting and opposing arguments;
- references across modalities;
- versions and changes;
- adoption signals;
- open questions;
- user-defined interpretation.

## 6. Shared evidence model

Follow mode and research mode must use the same underlying records.

A collected item can be:

- observed;
- matched;
- saved;
- annotated;
- linked to a claim;
- linked to an entity;
- placed on a timeline;
- marked as corroborating;
- marked as contradictory;
- cited in a report;
- excluded with a reason.

The user should never have to collect the same source twice just because they switched from following to researching.

## 7. Research objects

The data model should include:

- Workspace;
- Follow;
- ResearchProject;
- Incident;
- ResearchQuestion;
- Topic;
- Entity;
- Location;
- Source;
- Observation;
- Item;
- ItemVersion;
- Evidence;
- Claim;
- Annotation;
- Hypothesis;
- Relationship;
- TimelineEvent;
- Task;
- SavedSearch;
- Alert;
- Report;
- Export.

## 8. Research workflow

A typical workflow:

1. Create a workspace.
2. Choose a blank workspace or a template: Follow, Research, Incident, Field, or Idea.
3. Define the subject and scope.
4. Add keywords, entities, locations, and questions.
5. Discover and add sources.
6. Collect text, video, audio, documents, images, APIs, and other material.
7. Let Synoptic normalise, index, deduplicate, and classify observations.
8. Review the evidence stream.
9. Save relevant material.
10. Build a timeline, entity map, and claim set.
11. Track open questions.
12. Generate a cited briefing or export a research package.
13. Keep the workspace live for continued monitoring if desired.

## 9. Research versus AI

AI may help with:

- source discovery;
- query expansion;
- transcription;
- OCR;
- summarisation;
- clustering;
- entity extraction;
- comparison;
- question answering;
- report drafting.

AI must not:

- invent evidence;
- silently alter source content;
- present inference as fact;
- remove contradictory sources;
- replace the original source link;
- make the product unusable when AI is disabled.

Every generated statement should identify the evidence supporting it and whether it is:

- directly extracted;
- inferred;
- summarised;
- user-entered;
- unresolved.

## 10. Dashboard implications

The dashboard should support different layouts for different workspace types.

### Follow dashboard

- latest matching observations;
- what changed;
- alerts;
- source health;
- topic activity;
- timeline;
- saved filters.

### Research dashboard

- research questions;
- evidence inbox;
- claims and citations;
- notes;
- timeline;
- entity map;
- contradictions;
- tasks;
- report/export status.

### Incident dashboard

- incident status;
- chronology;
- live updates;
- affected entities;
- source confidence;
- corroboration;
- open questions;
- current assessment.

### Field dashboard

- developments;
- research papers;
- source map;
- terminology;
- trends;
- key entities;
- unanswered questions;
- recurring briefing.

Users should be able to switch modes or add mode-specific panels without moving their collected evidence.

## 11. Product rule

Synoptic is not only a place to consume updates.

It is a place to:

> follow a subject, investigate it, organise evidence about it, understand change over time, and produce a defensible result.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 22: SOURCE_DIRECTORY.md

Original path: SOURCE_DIRECTORY.md

BEGIN COMPLETE SOURCE COPY

# Synoptic source directory layer

Synoptic is not limited to the curated seed catalog. The source directory layer searches public registries at request time and returns inspectable candidates that the user can add to a workspace.

## Directories

- Open Data Inception: a global directory of more than 2,600 open-data portals.
- Datashades CKAN registry: a public directory of CKAN portals.
- Humanitarian Data Exchange: humanitarian, health, disaster, geospatial, and economic datasets.
- Data.gov CKAN catalog: government, economic, environment, health, science, and geospatial datasets.
- Zenodo: research outputs, datasets, and software records.
- OpenAlex: scholarly works, institutions, authors, and topics.
- Crossref: public DOI and publication metadata.
- Hugging Face datasets: public research and machine-learning datasets.

## API

- `GET /api/source-directory`
- `q` searches a registry.
- `family` filters by source family.
- `registry` limits the search to one or more registries.
- `limit` controls the returned page.

The response preserves the source URL, directory provenance, family, data role, access mode, country metadata, and description. A directory result is only metadata until the user explicitly adds it to a workspace.

## Free-first behavior

The directory layer does not require a paid data subscription. Some registries may impose fair-use limits or optional keys at higher volume; those are not required for normal browsing. Paid providers remain optional extensions and are not part of the baseline.

## Scope

Directory records are not automatically ingested. Synoptic avoids downloading thousands of datasets blindly. It lets the user search, inspect, select, and then add the sources that match the workspace scope.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 23: SOURCE_MODEL.md

Original path: SOURCE_MODEL.md

BEGIN COMPLETE SOURCE COPY

# Synoptic Source Model

Synoptic must support any source type that can provide information. RSS is only one connector, not the product's underlying assumption.

## Source principle

A source is anything that can produce observable information over time or on demand:

- text;
- web pages;
- feeds;
- video;
- audio;
- images;
- documents;
- structured data;
- software repositories;
- social/federated content;
- live streams;
- local files;
- user notes and submissions.

Every source must pass through a common pipeline while retaining modality-specific metadata and evidence.

## Source families

### Text and web

- RSS and Atom;
- JSON feeds;
- HTML pages;
- sitemaps;
- press-release pages;
- blogs;
- documentation;
- public forums;
- newsletters;
- email;
- user-pasted URLs;
- webpage change monitors.

### Video

- YouTube channels, playlists, and individual videos;
- Vimeo and other public video platforms;
- livestream metadata;
- public video RSS feeds;
- user-uploaded video files;
- local folders;
- webcam or network streams where explicitly configured;
- recorded meetings and presentations;
- public archives.

Video ingestion should be layered:

1. collect metadata, title, description, creator, URL, publication time, and tags;
2. obtain captions or transcripts when available;
3. optionally run local speech-to-text;
4. split transcripts into timestamped segments;
5. optionally extract keyframes;
6. optionally run OCR on keyframes;
7. optionally identify scenes, objects, locations, and named entities;
8. index transcript segments and visual evidence;
9. link every finding to the video timestamp and original source.

Synoptic should not need to download or redistribute the entire video to be useful. Metadata, permitted captions, user-provided files, local analysis, and timestamped links should be supported independently.

### Audio

- podcasts;
- radio and public audio feeds;
- YouTube audio;
- recorded meetings;
- local audio files;
- public livestream audio;
- user-provided recordings.

Audio processing can include metadata, transcript, speaker segments, timestamps, topics, entities, and searchable quotations.

### Images

- image pages;
- image galleries;
- public image feeds;
- uploaded images;
- screenshots;
- scanned documents;
- local folders;
- thumbnails and previews.

Image processing can include OCR, captions, EXIF metadata, perceptual hashes, visual similarity, detected entities, and links back to the original.

### Documents and files

- PDF;
- Markdown;
- plain text;
- Word and OpenDocument files;
- spreadsheets;
- presentations;
- archives;
- local folders;
- network-mounted folders;
- exported chat histories;
- user notes.

The original file, extracted text, metadata, page/slide/sheet location, and derived analysis must remain linked.

### Structured and machine sources

- REST and GraphQL APIs;
- JSON and XML;
- CSV and spreadsheet feeds;
- public datasets;
- databases;
- Git repositories;
- GitHub/GitLab/Forgejo events;
- webhooks;
- calendars;
- task systems;
- observability systems;
- custom scripts.

Structured sources should preserve the original payload, schema/version, request time, and record-level provenance.

### Social and federated sources

- Mastodon;
- Bluesky;
- Reddit;
- public Telegram channels;
- public Facebook pages;
- public community sites;
- ActivityPub;
- other platforms through official APIs or user-provided credentials.

Platform terms, authentication, rate limits, privacy, and deletion behavior must be handled per connector.

### Live sources

Later versions may support:

- live video;
- live audio;
- network streams;
- telemetry;
- event/webhook streams;
- continuously changing pages.

Live sources should produce time-windowed observations rather than pretending that a stream is one permanent document.

## Common source contract

Every connector must implement a common contract:

- source identity;
- source type and modality;
- configuration;
- authentication method;
- fetch or subscription operation;
- rate-limit behavior;
- last successful observation;
- failure status;
- raw observation storage;
- normalised item output;
- provenance;
- deletion/update behavior;
- licensing and access notes;
- health metrics.

A connector may produce one or more normalised items. For example:

- one video can produce metadata, transcript segments, keyframes, and detected events;
- one PDF can produce pages, tables, figures, and text sections;
- one API response can produce hundreds of records;
- one live stream can produce time-windowed observations.

## Common evidence model

Every derived result must link to its evidence:

- URL;
- file ID;
- video timestamp;
- audio timestamp;
- page number;
- slide number;
- spreadsheet cell or range;
- API record ID;
- repository commit or issue;
- image region where available;
- collection time;
- transformation used.

This lets a user inspect the original material instead of trusting an unexplained summary.

## Free-first source policy

The free baseline should support:

- public RSS/Atom;
- public web pages;
- public sitemaps;
- public video metadata and feeds;
- permitted captions;
- local video/audio/image/document files;
- local speech-to-text and OCR where available;
- public repositories;
- public datasets;
- manual URLs and uploads;
- webhooks and user-controlled scripts.

Optional credentials may unlock:

- commercial APIs;
- platform APIs;
- premium transcripts;
- hosted speech-to-text;
- hosted OCR;
- hosted vision models;
- licensed databases;
- paid search indexes;
- specialist data feeds.

Paid services must expand coverage or convenience, not be required for the platform to function.

## UI implications

The source manager must allow users to add:

- a URL;
- a feed;
- a channel;
- a playlist;
- a podcast;
- an email address;
- a file or folder;
- an API;
- a repository;
- a webhook;
- a live stream;
- a custom connector.

The dashboard should identify the modality of each item with clear icons and filters:

- text;
- video;
- audio;
- image;
- document;
- structured record;
- live observation.

The same workspace can combine all modalities. A user should be able to ask for:

- every new article and video about a topic;
- changes in a website and a repository;
- new podcast episodes with matching transcript segments;
- video evidence related to an event;
- updates across documents, APIs, and social sources;
- a timeline combining text, audio, video, and structured observations.

## Implementation order

1. Keep the existing RSS and webpage connectors.
2. Generalise the connector and observation interfaces.
3. Add source type and modality metadata.
4. Add local document ingestion.
5. Add YouTube/public video metadata and transcript ingestion.
6. Add audio and local media transcription.
7. Add image OCR and metadata extraction.
8. Add repository and API connectors.
9. Add live-source abstractions.
10. Add modality-aware dashboard filters and evidence views.

Synoptic is an information aggregation platform, not an RSS reader with extra buttons.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 24: WHISTLEBLOWING.md

Original path: WHISTLEBLOWING.md

BEGIN COMPLETE SOURCE COPY

# Whistleblowing and Secure Tip-Line Mode

Synoptic may include an optional whistleblowing mode for organisations, journalists, researchers, NGOs, watchdogs, and trusted groups that need to receive sensitive reports and evidence.

This is not a normal contact form and must not share the normal application's data model or logging behavior.

## Core purpose

A configured recipient organisation can publish a secure submission endpoint where a source can:

- submit a report anonymously;
- submit confidentially with an identity;
- upload documents, images, audio, and video;
- describe an incident;
- answer structured questions;
- communicate through a protected follow-up channel;
- check the status of a report using a secret receipt;
- send additional evidence later.

Synoptic should not become the default recipient of every report. Each secure tip line must have an explicitly configured recipient organisation and clearly display who operates it.

## Use proven architecture

The project should study and, where appropriate, integrate with or deploy established open-source systems such as SecureDrop and GlobaLeaks rather than inventing a new anonymous-submission protocol.

SecureDrop uses Tor, limits metadata collection, encrypts submissions, separates journalist review from the public-facing service, and recommends isolated environments for opening submitted files. GlobaLeaks provides encrypted reports, anonymous follow-up, multimedia exchange, audit logs, configurable retention, and Tor integration. These are reference architectures, not features to copy casually.

## Submission modes

### Anonymous

The system collects no declared identity and minimises network, browser, device, and account metadata.

The source receives a secret receipt or passphrase that allows them to return to the report.

### Confidential

The source provides an identity to the recipient, but the platform protects the report and limits access to authorised recipients.

### Identified

The source chooses to provide contact information and accepts ordinary identity handling.

The selected mode must be clearly displayed before submission.

## Security architecture

A secure tip line should include:

- a dedicated submission service;
- a separate recipient/reviewer service;
- end-to-end encryption or client-side encryption where possible;
- encryption at rest;
- narrowly scoped recipient keys;
- secure key rotation;
- separate administrative and recipient roles;
- Tor onion-service support where appropriate;
- no third-party analytics;
- no advertising scripts;
- no persistent tracking cookies;
- minimal or zero IP logging;
- minimal browser and device logging;
- strict retention and deletion policies;
- security audit logging that does not reveal source identity;
- rate limiting designed not to create identifying patterns;
- abuse protection that does not require invasive identity collection.

The public submission service should not be able to decrypt reports. Reviewers should access reports through a separate authenticated environment.

## File handling

Submitted files are dangerous as well as sensitive.

The review workflow should:

1. receive the encrypted file;
2. preserve the original in restricted storage;
3. create a safe working copy;
4. scan for malware in an isolated environment;
5. extract metadata only in a controlled environment;
6. create a metadata-scrubbed derivative where appropriate;
7. prevent automatic opening or rendering on ordinary workstations;
8. record the transformation history;
9. let the reviewer compare original and sanitised versions;
10. delete temporary processing copies according to policy.

Supported evidence may include:

- PDF;
- office documents;
- images;
- screenshots;
- audio;
- video;
- archives;
- source code;
- database exports;
- emails;
- logs;
- structured data.

Metadata cleaning must never be treated as proof of anonymity. A document can identify its source through content, writing style, unique access, timestamps, or other contextual clues.

## Secure follow-up

A source should be able to return without creating a normal account.

The follow-up channel should support:

- secure messages;
- recipient replies;
- additional uploads;
- questions and answers;
- requests for clarification;
- source-controlled deletion where appropriate;
- notification of report status;
- secret receipt or passphrase authentication.

The system should warn that losing the secret receipt may make recovery impossible unless the recipient has configured an approved recovery mechanism.

## Recipient workflow

Recipients need a controlled case workspace:

- new reports;
- triage status;
- severity;
- category;
- assigned reviewers;
- evidence inventory;
- secure notes;
- source conversation;
- claims and verification;
- related reports;
- timeline;
- legal or editorial review;
- publication decision;
- retention deadline;
- deletion status;
- audit history.

Reports should be separated by tenant or organisation. A recipient must not see another organisation's reports.

## Integration with Synoptic research

A recipient may convert an accepted report into a Synoptic research project or incident workspace.

The conversion must be deliberate and auditable.

The system should preserve:

- original report;
- original attachments;
- sanitized working copies;
- source-provided claims;
- reviewer notes;
- verification status;
- chain of custody;
- access history;
- publication decisions.

Sensitive reports must never automatically appear in public dashboards, shared workspaces, search indexes, AI context, analytics, or exports.

## AI restrictions

AI processing must be disabled by default for whistleblower submissions.

If an organisation explicitly enables AI:

- the organisation must choose local or external processing;
- external providers require explicit consent and configuration;
- source identity and unnecessary metadata should be removed first;
- private reports must not be used to train external models;
- prompts and outputs must be access-controlled;
- every generated claim requires source evidence;
- reviewers must be told when AI was used;
- model failure must not change the original evidence;
- the organisation must be able to disable AI immediately.

Local processing is preferred for sensitive reports.

## Threat model

The deployment must explicitly document which threats it addresses:

- ordinary network surveillance;
- malicious hosting providers;
- database compromise;
- stolen backups;
- compromised reviewer workstation;
- malicious uploaded files;
- unauthorised recipients;
- insider misuse;
- traffic analysis;
- source self-identification;
- legal demands;
- denial of service;
- malicious or fraudulent submissions.

No system can guarantee perfect anonymity. The product must not make such a promise.

The source-facing interface should provide clear operational-security guidance, including warnings that:

- the user's network may observe that they visited a service;
- uploaded files may contain identifying metadata;
- writing style and unique access can reveal identity;
- a source's device may be compromised;
- the recipient's organisation may be compelled or compromised;
- the platform cannot protect a source who voluntarily reveals their identity.

## Deployment model

A secure tip line should be deployable:

- on infrastructure controlled by the recipient organisation;
- as a dedicated isolated installation;
- behind a Tor onion service;
- on a separate server from ordinary Synoptic workspaces;
- with offline or air-gapped review capability;
- with encrypted backups controlled by the recipient;
- without requiring the central Synoptic project to receive report contents.

Hosted deployments must clearly identify the hosting operator and data jurisdiction.

## Retention and deletion

The recipient controls retention policy.

The system should support:

- short default retention;
- per-report retention;
- automatic expiry;
- secure deletion workflows;
- deletion of temporary processing files;
- backup expiration;
- legal hold;
- export to controlled offline storage;
- audit records that avoid leaking report content or identity.

Keeping sensitive data forever increases risk and should not be the default.

## Public publishing

Whistleblowing mode must separate:

- receiving a report;
- investigating a report;
- verifying evidence;
- deciding whether to publish;
- publishing a redacted result.

No report should be published automatically.

If a report becomes public, the organisation must choose:

- what evidence to publish;
- what metadata to remove;
- what source identity protections remain;
- whether the source has agreed to publication;
- whether legal and safety review is complete.

## Acceptance criteria

Whistleblowing mode is successful when:

1. an organisation can deploy an isolated tip line;
2. a source can submit anonymously or confidentially;
3. submissions are encrypted in transit and at rest;
4. the service minimises identifying metadata;
5. files are processed in an isolated review workflow;
6. the source can return for secure follow-up;
7. recipients can triage and verify reports;
8. sensitive reports cannot enter normal dashboards accidentally;
9. AI is disabled by default;
10. retention and deletion are explicit;
11. the deployment documents its threat model;
12. the system never promises perfect anonymity;
13. the design is independently audited before high-risk use.

## Important implementation rule

Synoptic should not write its own cryptographic protocol for this feature. It should integrate mature, externally reviewed components and follow established secure-submission architectures.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

---

## Consolidated source document 25: docs/design/SYNOPTIC_UI_REFERENCE.md

Original path: docs/design/SYNOPTIC_UI_REFERENCE.md

BEGIN COMPLETE SOURCE COPY

# Synoptic UI reference

![Approved Synoptic interface reference](./synoptic-ui-reference.webp)

This image is the approved visual reference for the Synoptic desktop GUI. It is
not a KILN reference and it is not optional inspiration. The installed GUI must
retain this three-mode presentation:

- **Command Center** — high-density monitoring, evidence stream, alert queue,
  source health, and timeline.
- **Research Desk** — project tree, question/evidence workflow, source
  inspector, citations, timeline, and notes.
- **Modular World View** — configurable map, live source, activity chart,
  source grid, global timeline, watchlist, and widget area.

The reference defines the visual hierarchy, dark shell, typography scale,
panel density, sidebar navigation, top search bar, workspace switching, and
three-mode selector. Existing Synoptic capabilities remain underneath this
interface: source ingestion, independent source health, evidence retention,
research packets, search, discovery, voice commands, analysis, exports,
adaptive resource mode, and headless API operation.

KILN may only contribute implementation code where it helps produce a reliable
Linux desktop package. It does not define Synoptic's appearance, navigation, or
product scope.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

END COMPLETE SOURCE COPY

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

P0-001 — Source-kind contract mismatch. The source catalog contains atom entries, while schemas do not accept atom consistently. Public-data metadata advertises weather and FIRMS, but the connector dispatcher and source schemas do not make those paths executable. **Resolved in the connector-contract batch:** `atom` is an explicit feed dispatch kind, `firms` is accepted by both source schemas, and weather/FIRMS URL configuration is validated and dispatched through their public-data implementations.

P0-002 — ReliefWeb is advertised but the dispatcher supplies no required app name, so the normal path fails deterministically. **Resolved in the connector-contract batch:** `appname` is parsed from the source URL and omission fails before network access with a typed configuration error. The required source URL form is `https://api.reliefweb.int/v1/reports?appname=<registered-app-name>`.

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

P0-015 — COMPLETE: browser voice commands now require preview and explicit confirmation, enforce stale-session protection and cancellation, and record a workspace-scoped audit trail. See the P0-015 completion record below.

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

# 13. Latest Phase 0 authority addendum

This addendum is newer than any earlier archived copy in this file.

## Phase 0 work-item inventory

| ID | Work item | Status | Gate |
|---|---|---|---|
| SYN-P0-001 | Reconcile complete repository inventory | Partial | G0 |
| SYN-P0-002 | Reconcile implementation ledger and status vocabulary | Partial | G0 |
| SYN-P0-003 | Correct stale README and supporting-document claims | Partial | G0 |
| SYN-P0-004 | Reconcile source catalog, schemas, dispatch, and tests | Planned | G0 |
| SYN-P0-005 | Resolve ingestion lock, transaction, provenance, SSRF, migration, and search defects | Planned | G0 |
| SYN-P0-006 | Isolate tests and add baseline route/failure coverage | Planned | G0 |
| SYN-P0-007 | Reconcile frontend labels, voice safety, manifest import, and PWA claims | Planned | G0 |
| SYN-P0-008 | Reconcile Debian, Docker, dependency, and CI qualification | Planned | G0 |
| SYN-P0-009 | Regenerate and verify the consolidated source archive | Partial | G0 |
| SYN-P0-010 | Record actual test/build/package/deployment evidence and close G0 | Planned | G0 |

## Current gate decision

G0 is OPEN. Phase 1 has not started. The active phase is Phase 0. Work may proceed in parallel only on the items above or their direct verification. No Phase 1 or later work may begin.

## Complete repository inventory correction

The live tree currently contains 84 tracked files, including app/__init__.py, app/services/__init__.py, app/services/source_catalog.json, and docs/design/synoptic-ui-reference.webp. There is no app/services/source_catalog.py. The inventory in any earlier section that differs from this statement is superseded.

## Archive synchronization metadata

Archive source tree SHA: a55634953e0d1a5b64d8a315c1c218995028dff3
Archive generated from live main: 2027-01-02
Source blob SHAs:
- ACCESS_RESILIENCE.md: 412f048ad3ea21c7b2292fe4646891b4661aaab9
- AGENTS.md: 53f32da7764521dea45f62ed3f1f59c1d332d481
- BRAINSTORMING.md: eb29ba74c02a9ccacac5a6ba3b1c388ba5cea984
- CAPABILITIES_AND_PRODUCT_PILLARS.md: a91576f040ab12faf96390ea5d91b86b1b09e4ed
- CONFLICT_SITUATIONAL_AWARENESS.md: 21b4880eaa8905babacd9f8721c58159e068b41b
- DASHBOARD_MODES.md: 4434b4e172ecfa502b3b6ddfeede9cf59840c662
- DISCOVERY_AND_FIRST_RUN.md: 1086d90cff927272261b57671e894187278f1ae7
- FIELD_AND_EMERGENCY_MODE.md: b351e53d1ac3a02931e8914220e6fcfd33669185
- FRESHRSS_ASSESSMENT.md: 068905bb3a2e3f5347ccdffcc8b8bb7af08529bf
- GODS_EYE_VIEW_INTEGRATION_ROADMAP.md: 8c36d791b55c8c35c16af4e5bd83479586aa3d55
- HUMANITARIAN_MOVEMENT_SAFETY.md: 66165fee3e3fb089bc8e807d38213c2242404979
- LAPTOP_TESTING.md: bda1358e4da987facc282258d65e85b5099c2007
- LIVE_STREAMING.md: deacd4a9dffc608984a37d622983a6aa1bf61aa1
- NON_CENSORSHIP_AND_USER_CONTROL.md: b6a6914ba475d095ae04ccf34e829f37b29fe59c
- OSINT_CAPABILITIES.md: 6facf0ecb2f84bb9bf7f858c72a8cda9a75a9659
- PLATFORM_COMPLETION_SPEC.md: 86c04d00b987d6251193f9cb6e84529434af9c93
- PLATFORM_IMPLEMENTATION_LEDGER.md: cc01b4ba70375e57db132aa4a0c070b41c7a3c5e
- PLATFORM_INTEGRATION_RESEARCH.md: 27a75957d74b6ea972e3ae2159aa7462274c1dae
- PROFILE_ROADMAP.md: 95b0cc7c02d5f2d6d9fe2c18cef02902f787a35b
- README.md: 82f1b63bae8ebc2b70ecdf476e2c3c128ba19a7a
- RESEARCH_AND_TRACKING.md: 01d29a80424bb9a9fca7147ac318528521127540
- SOURCE_DIRECTORY.md: 2c59a75ac2f577922dea2b3031629d2779889cac
- SOURCE_MODEL.md: 7c5a6599cf3401788dfe35be5a23d05f1dcc9b6e
- WHISTLEBLOWING.md: 587f1d2d39a1c3c01493062879f5a10eefcdaaee
- docs/design/SYNOPTIC_UI_REFERENCE.md: 2ce3281b11aa0201d8afe7fc0391b24742fc05bb

# 14. Latest synchronized complete source archive

The following copies are synchronized from the live supporting files at the metadata above. Sections 1–13 control authority, status, order, and gates; this archive preserves all source requirements and research material in one file.

### ACCESS_RESILIENCE.md

Original source copy, synchronized from main:

# Access Resilience and Censorship Resistance

Synoptic should remain useful when a user's network, region, ISP, institution, or government blocks or filters information.

This is an access-resilience requirement, not a single-provider feature.

## Objective

When a source is inaccessible from the user's current network, Synoptic should:

- detect that access is restricted;
- explain what failed;
- try an available authorised alternative route;
- use alternate official sources or mirrors;
- preserve previously collected evidence;
- keep collecting through a user-controlled remote collector where configured;
- avoid exposing the user's research interests unnecessarily.

Synoptic should never pretend that a source was successfully checked when it was not.

## User-controlled access routes

A user may configure one or more egress routes:

- direct connection;
- HTTP proxy;
- HTTPS proxy;
- SOCKS5 proxy;
- user-owned VPN;
- user-owned remote collector;
- Tor routing where appropriate;
- a self-hosted relay;
- a trusted server in another region;
- an organisation's approved gateway;
- local network access;
- delayed synchronisation from another device.

The user must explicitly enable these routes. Synoptic should not silently route data through an unknown third party.

## Remote collectors

A remote collector is a Synoptic worker deployed by the user on another network or server.

It can:

1. fetch an authorised source;
2. normalise the result;
3. encrypt the observation;
4. send only the required data to the user's Synoptic instance;
5. optionally discard the raw response after processing.

The collector should not need access to the user's complete workspace. It should receive only the source jobs assigned to it.

Possible deployments:

- a second home connection;
- a trusted friend's server;
- a VPS;
- a work or research institution's approved server;
- a self-hosted machine in another country;
- a mobile device acting as a temporary collector.

## Alternate-source resolution

When a source is blocked, Synoptic can look for:

- the same publisher's alternate domain;
- an official regional domain;
- an official RSS or Atom endpoint;
- a public API;
- a publisher's podcast or video feed;
- a public mirror operated by the same organisation;
- an official social or federated account;
- a public archive where use is permitted;
- a different primary source reporting the same event;
- a user-provided copy or local file.

Alternate sources must be labelled clearly. Synoptic must never silently present a different source as if it were the original.

## Censorship detection

The source-health system should distinguish ordinary failure from likely network restriction.

Useful signals include:

- DNS resolution failure;
- connection timeout;
- connection reset;
- HTTP block page;
- TLS interception or certificate mismatch;
- region-specific response;
- different results from configured collectors;
- robots or permission denial;
- authentication failure;
- provider outage;
- rate limiting;
- malformed source.

The UI should show:

- direct route status;
- alternative route status;
- last successful observation;
- failure reason;
- timestamp;
- collector used;
- whether the content may be stale.

Detection must be conservative. A failed request is not automatically proof of censorship.

## Privacy

Access resilience can expose sensitive information if implemented badly.

Requirements:

- do not log full URLs by default;
- do not log user queries in relay infrastructure;
- minimise collector metadata;
- encrypt collector-to-server communication;
- rotate collector credentials;
- support one-time or scoped collector tokens;
- isolate users and workspaces;
- keep API keys in the user's secret store;
- make telemetry opt-in;
- show which route was used;
- allow the user to delete route history;
- avoid centralised lists of what every user is researching.

## Local-first fallback

When no route is available, Synoptic should continue to provide:

- previously collected items;
- local files;
- cached metadata;
- saved evidence;
- downloaded material the user is authorised to retain;
- local search;
- local timelines;
- notes and annotations;
- exports;
- manually imported sources.

The system should make staleness visible instead of hiding it.

## Live media resilience

For live sources, Synoptic can support:

- alternative official player URLs;
- official regional endpoints;
- audio-only alternatives;
- radio alternatives;
- captions or transcript feeds;
- official social live feeds;
- user-configured remote collectors;
- fallback broadcasters;
- schedule and status information.

Synoptic should not bypass DRM, pirate streams, remove paywalls, defeat authentication, or redistribute a broadcaster's stream without permission.

## Content integrity

A remote route or alternate source must not weaken evidence integrity.

Each observation should record:

- source URL;
- collector identity;
- route type;
- collection timestamp;
- response timestamp;
- content hash;
- parser version;
- whether the content was complete or partial;
- whether it came from an alternate source;
- whether it was verified against another observation.

If two routes return different content, Synoptic should preserve both observations and flag the difference.

## Operational modes

### Direct mode

Use the user's normal network. This is the default.

### Privacy route mode

Use a user-configured proxy or privacy network for selected sources.

### Remote collector mode

Assign blocked or region-sensitive sources to a user-owned collector.

### Resilient mode

Try the configured route set in priority order, record failures, and use approved alternatives.

### Offline mode

Use local evidence, cached items, and delayed synchronisation.

The user should be able to choose the mode globally or per source.

## User experience

When a source is blocked, show a useful message:

- Source unavailable through the direct route.
- Last successful collection: time.
- Alternative route available: yes/no.
- Alternate source available: yes/no.
- Content currently displayed: current/stale/partial.
- Action: retry, use collector, add proxy, open official page, or add alternative source.

Do not turn access failures into unexplained blank panels.

## Legal and safety boundary

Synoptic may help users reach information through user-controlled, authorised, and lawful routes.

It must not:

- break DRM;
- defeat authentication;
- steal or reuse credentials;
- bypass paid access without permission;
- pirate broadcasts;
- exploit network infrastructure;
- conceal unauthorised activity;
- launch uncontrolled proxies;
- perform covert mass scraping;
- redistribute content against its licence.

The platform should provide transparency, user control, and source attribution while reducing unnecessary dependence on a single network route.

## Acceptance criteria

Access resilience is successful when:

1. a blocked source is detected and clearly labelled;
2. the user can configure an authorised alternative route;
3. a remote collector can fetch selected sources;
4. the user's complete workspace is not exposed to the collector;
5. alternate sources are clearly distinguished;
6. cached evidence remains searchable offline;
7. route and source health are visible;
8. the system never claims to have current data when it only has stale data;
9. content integrity is preserved across routes;
10. no DRM, authentication, paywall, or unauthorised broadcast bypass is required.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

End source copy.


### AGENTS.md

Original source copy, synchronized from main:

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

End source copy.


### BRAINSTORMING.md

Original source copy, synchronized from main:

# Synoptic — Product Brainstorming and Master Concept

> **Tagline:** See what matters.

## 1. Product decision

**Synoptic** is a user-configurable intelligence and monitoring platform.

It is not a conflict dashboard, war dashboard, geopolitical dashboard, or fixed news product. The user decides what Synoptic watches. A user can create a workspace for any subject, area, project, organisation, market, technology, place, profession, hobby, research question, or combination of topics.

The product should help a person answer:

- What changed?
- What is new?
- What is important?
- What sources are saying it?
- What evidence supports it?
- What should I look at next?
- What requires my attention now?

The core value is turning many changing information sources into a clear, user-controlled view without forcing the user into a single industry or editorial agenda.

## 2. Why Synoptic

“Synoptic” is a real word associated with seeing a subject as a whole and forming an overview from multiple perspectives. It communicates synthesis, breadth, and clarity without using a fabricated compound name or narrow category label.

The brand must remain:

- broad enough for any monitoring domain;
- credible for serious research and professional use;
- understandable internationally;
- easy to pronounce;
- suitable for a website, desktop app, server deployment, API, and mobile interface;
- extensible into product features such as Synoptic Workspaces, Synoptic Briefs, Synoptic Sources, and Synoptic Alerts.

The name is a product candidate, not a substitute for formal trademark, company-name, and domain clearance before launch.

## 3. Product vision

Build a free-first, open, cross-platform, self-hostable information workspace that lets each user define their own world of interest.

Synoptic should combine:

- source collection;
- source organisation;
- topic and entity tracking;
- change detection;
- deduplication;
- relevance ranking;
- optional summarisation;
- evidence and citation preservation;
- timelines;
- dashboards;
- alerts;
- saved searches;
- user-defined rules;
- optional external providers and API keys.

The platform must be genuinely useful without requiring a subscription, mandatory data provider, or paid API.

## 4. What Synoptic is not

Synoptic must not be designed as:

- a permanent conflict-news dashboard;
- a centrally editorialised news feed;
- a product that requires one expensive commercial intelligence database;
- a paywalled data broker;
- a black-box AI that hides source evidence;
- a dashboard with decorative widgets but no real data;
- a service that silently sends private user data to external AI providers;
- a platform that assumes every user wants the same topics.

Conflict monitoring can be one template, but it must be no more important than technology, local government, business, research, cybersecurity, climate, transport, education, entertainment, or any other user-defined subject.

## 5. Main user experience

### 5.1 First launch

The user can:

1. create a workspace;
2. choose a name and description;
3. enter subjects in natural language;
4. add keywords, phrases, entities, locations, domains, organisations, people, products, or technologies;
5. select free built-in sources;
6. optionally add a feed, website, API key, or private source;
7. choose update frequency;
8. choose how much processing and alerting they want;
9. see the first collected items and configure the dashboard.

A user should be able to start with only a topic and no account, paid service, or API key.

### 5.2 Workspaces

Every workspace is independent and can contain:

- topics;
- tracked entities;
- geographic areas;
- source groups;
- filters;
- rules;
- dashboard layouts;
- saved views;
- alert policies;
- notes;
- exports;
- sharing permissions.

Examples:

- “My local area”
- “Open-source security tools”
- “Companies I am researching”
- “A product launch”
- “A scientific field”
- “A political issue”
- “A specific building project”
- “Technology competitors”
- “My personal projects”
- “A hobby or sports team”
- “Any combination of the above”

### 5.3 Dashboard

The dashboard should be modular and user-controlled. Initial widgets:

- newest relevant items;
- what changed since the last visit;
- top developments;
- timeline;
- source distribution;
- topic/entity activity;
- geographic view where location data exists;
- duplicate and corroboration view;
- “why this matters” explanation;
- saved searches;
- watchlist;
- unresolved questions;
- source health;
- ingestion errors;
- alert history;
- notes and annotations.

Users can rearrange, hide, resize, duplicate, and configure widgets.

### 5.4 Item view

Each item should show:

- title;
- source;
- publication and collection time;
- original URL;
- extracted text or excerpt where legally permitted;
- detected topics, entities, and locations;
- relevance explanation;
- duplicate/related items;
- corroborating or contradicting sources;
- changes compared with earlier versions;
- confidence and provenance;
- user notes;
- export/share controls.

Synoptic must preserve a path back to the original source. AI-generated text must never replace evidence.

## 6. Core capabilities

### 6.1 Source ingestion

Built-in free-first connectors:

- RSS and Atom feeds;
- website pages;
- sitemaps;
- public press-release pages;
- public documentation pages;
- public blogs;
- public forums where access and terms permit;
- GitHub repositories, releases, issues, and commits through public pages or optional API access;
- public government portals;
- public scientific repositories and publication feeds;
- public datasets;
- email feeds where the user supplies access;
- local files and folders;
- manually pasted URLs and documents;
- user-created webhooks.

Connectors must have clear status, rate limits, last successful fetch, next fetch, failure reason, and source terms/limitations.

### 6.2 Normalisation

Every collected record should be converted into a common internal format:

- stable item ID;
- canonical URL;
- source ID;
- title;
- author or publisher;
- publication time;
- collection time;
- language;
- raw metadata;
- extracted text;
- content hash;
- media links;
- entities;
- locations;
- topics;
- provenance;
- licensing/access notes.

### 6.3 Deduplication and clustering

Synoptic should identify:

- exact duplicates;
- syndicated copies;
- near-duplicate articles;
- updates to an existing article;
- multiple reports about the same event;
- source disagreements;
- source chains and citations.

Users should be able to see both the concise cluster and the individual source records.

### 6.4 Relevance

Relevance must be configurable. The system should support:

- exact keywords;
- phrase matching;
- Boolean expressions;
- entity matching;
- location matching;
- source weighting;
- language filters;
- date windows;
- regular expressions for advanced users;
- inclusion and exclusion rules;
- “similar to this item”;
- user feedback such as relevant, irrelevant, and mute source.

The first version should work without an LLM. Embeddings and LLM ranking can be optional enhancements.

### 6.5 Summaries and analysis

Synoptic can provide:

- short summaries;
- multi-source briefings;
- timeline summaries;
- change summaries;
- comparison views;
- question answering over the user’s collected evidence;
- suggested follow-up searches;
- contradictions and uncertainty.

Every generated claim should link to the source items supporting it. The system should distinguish:

- directly observed source text;
- deterministic extraction;
- model-generated interpretation;
- user-entered notes;
- unverified inference.

### 6.6 Change detection

Useful change types include:

- new page;
- changed page;
- removed page;
- changed number or status;
- new release;
- new issue or commit;
- new publication;
- newly detected entity;
- change in source frequency;
- change in sentiment or language, if enabled;
- first appearance of a keyword;
- disappearance of a previously present term.

### 6.7 Alerts

Users can create alerts based on:

- new matching item;
- high-priority item;
- detected change;
- source outage;
- event cluster reaching a threshold;
- new entity relationship;
- scheduled digest;
- absence of expected updates.

Delivery options:

- in-app;
- email;
- webhook;
- generic HTTP callback;
- desktop notification;
- Matrix, Discord, Slack, or other integrations where the user supplies credentials;
- local notification through a self-hosted deployment.

Alerts should include the evidence link and explain why they fired.

## 7. Free-first data model

The most important product constraint is:

> Synoptic must remain fully functional without paid data subscriptions or mandatory API keys.

### 7.1 Free baseline

The free baseline should support:

- RSS/Atom;
- public web pages;
- sitemaps;
- manual sources;
- public repositories;
- public government and scientific feeds;
- local files;
- basic keyword and rule matching;
- deterministic deduplication;
- local storage;
- local dashboards;
- local exports;
- scheduled polling;
- email and webhook delivery configured by the user;
- optional local models.

No paid provider should be required for the basic product to work.

### 7.2 Optional provider model

Paid services and API keys are allowed, but optional and user-controlled.

Each provider must have:

- its own connector;
- explicit enable/disable state;
- key stored securely;
- cost/usage display where the provider exposes it;
- rate-limit handling;
- failure fallback to free sources;
- source attribution;
- exportable configuration;
- no hidden vendor lock-in.

Users may add their own keys for:

- commercial search;
- commercial news databases;
- LLMs;
- embeddings;
- translation;
- geocoding;
- maps;
- social platforms;
- email providers;
- collaboration tools;
- specialist industry data.

Paid sources should increase coverage or convenience, not unlock the basic product.

### 7.3 Avoiding paid data dependency

Synoptic should not promise “all information” or silently scrape sources in violation of terms. It should:

- respect robots.txt where applicable;
- respect source terms and rate limits;
- identify source licensing restrictions;
- store metadata and links when full-text storage is not permitted;
- support user-hosted connectors;
- provide a connector health and compliance record;
- make source removal straightforward;
- avoid redistributing content that Synoptic is not licensed to redistribute.

## 8. Local-first and privacy

Recommended default:

- local application or self-hosted server;
- local SQLite database for single-user installations;
- optional PostgreSQL for multi-user/server installations;
- encrypted secrets;
- no telemetry by default;
- explicit opt-in diagnostics;
- local processing where possible;
- configurable retention;
- delete/export all data;
- private workspaces remain private;
- API keys never appear in logs or client bundles.

The hosted version, if created later, should use the same open data and connector model rather than making the hosted service the only viable product.

## 9. Technical direction

### 9.1 Recommended stack

Backend:

- Python;
- FastAPI;
- Pydantic models;
- SQLAlchemy or SQLModel;
- SQLite initially;
- PostgreSQL for production multi-user deployments;
- async HTTP clients;
- background jobs through a clear queue/scheduler abstraction;
- Docker and Docker Compose;
- REST API plus WebSocket or Server-Sent Events for live updates.

Frontend:

- TypeScript;
- React;
- responsive web UI;
- accessible component system;
- PWA support;
- desktop packaging with Tauri;
- optional mobile wrapper or later native clients.

Deployment targets:

- local desktop;
- Linux headless server;
- Docker;
- Docker Compose;
- VPS;
- home server;
- NAS;
- Kubernetes later if justified;
- Windows, macOS, and Linux desktop packages;
- browser access from phones and tablets.

The web application must remain the primary interface so a headless server is a first-class deployment target.

### 9.2 Architecture principles

- connector plugins are isolated from core processing;
- ingestion is idempotent;
- source failures do not stop the whole system;
- processing jobs are observable and retryable;
- user data and provider credentials are separated;
- every derived result has provenance;
- API and UI use the same application services;
- no direct hidden calls from UI components to external providers;
- deterministic functionality remains available if AI services are disabled;
- free connectors are treated as production features, not demos.

### 9.3 Suggested service boundaries

- API and authentication;
- workspace service;
- source registry;
- connector runner;
- fetch/cache layer;
- parser and extractor;
- normalisation service;
- deduplication and clustering;
- relevance/rules engine;
- optional AI enrichment;
- alert and notification service;
- export service;
- scheduler;
- audit and health service.

A modular monolith is preferred initially. Split services only when real operational needs justify it.

## 10. Data and storage model

Core entities:

- User;
- Workspace;
- WorkspaceMember;
- Topic;
- Entity;
- Location;
- Source;
- SourceGroup;
- Connector;
- FetchJob;
- RawDocument;
- NormalisedItem;
- ItemVersion;
- Cluster;
- Relationship;
- Rule;
- Filter;
- Dashboard;
- Widget;
- Alert;
- Notification;
- ProviderCredential;
- Annotation;
- Export;
- AuditEvent.

The model must preserve historical versions and the relationship between a generated summary and the exact records it used.

## 11. Competitor landscape

Synoptic should learn from adjacent products without copying their positioning.

### 11.1 General monitoring and aggregation

1. **Feedly** — RSS/news aggregation, AI-assisted feeds, source and topic monitoring, with paid capabilities and provider limits.
2. **Inoreader** — RSS, websites, newsletters, monitoring rules, filters, and alerts; free and paid tiers.
3. **Google Alerts** — keyword-based web alerts delivered by Google’s own index.
4. **Talkwalker Alerts** — web/social monitoring alerts with a free entry product.
5. **NewsBlur** — RSS/news reading and filtering, with self-hosting/open-source elements.
6. **FreshRSS** — self-hosted RSS reader; strong privacy and free operation but narrower than Synoptic.
7. **Miniflux** — lightweight self-hosted RSS reader; intentionally focused rather than broad intelligence.
8. **Newsboat/NetNewsWire** — local/open feed readers that rely on feeds and do not provide a complete intelligence workspace.
9. **Visualping** — webpage change detection with user-defined pages and paid limits.
10. **Distill.io** — page monitoring and change alerts with local/browser/server options and paid limits.

### 11.2 Commercial intelligence and monitoring

11. **Meltwater** — commercial media/social monitoring using licensed and indexed data.
12. **Brandwatch** — commercial consumer/social intelligence using platform and licensed data.
13. **Mention** — brand and keyword monitoring across web and social sources.
14. **AlphaSense** — commercial market and research intelligence using licensed content and proprietary search.
15. **Factiva** — licensed news and business information from Dow Jones and partner sources.
16. **Bloomberg Terminal** — paid proprietary financial, market, news, and analytics data.
17. **Event Registry** — structured global news/event data with API access and commercial plans.
18. **GDELT** — large public global news/event data project with open access and technical limitations.
19. **Morrow** — personal intelligence monitoring across companies, technologies, markets, and questions; a close conceptual reference for continuous monitoring and evidence-linked synthesis.
20. **Obsidian/Notion-style research workspaces** — user-controlled notes and knowledge systems that can be extended with feeds, plugins, and automations but do not natively provide Synoptic’s full ingestion-to-alert pipeline.

### 11.3 Competitive distinction

Synoptic should differentiate by combining:

- arbitrary user-defined scope;
- free-first operation;
- self-hosting;
- optional bring-your-own-key providers;
- source and evidence transparency;
- modular dashboards;
- deterministic operation without AI;
- configurable automation;
- local and server deployment;
- one system spanning feeds, web pages, documents, repositories, APIs, and user data.

Synoptic is not trying to be the largest licensed news database. It is the user’s configurable information operating layer.

## 12. Product modes

The same platform can offer templates without forcing a fixed identity:

- research workspace;
- local area monitor;
- company/market monitor;
- product and competitor monitor;
- project monitor;
- cybersecurity and technology monitor;
- academic/scientific monitor;
- public policy monitor;
- media monitor;
- personal knowledge monitor;
- software repository monitor;
- event monitor;
- custom blank workspace.

Templates should be optional presets that users can edit completely.

## 13. Search and discovery

Search should work across:

- collected titles;
- extracted content;
- entities;
- locations;
- source metadata;
- tags;
- notes;
- saved queries;
- historical versions;
- clusters;
- relationships.

Advanced users should be able to write query expressions. New users should be able to describe what they want in plain language and then inspect/edit the generated rules.

## 14. Explainability and trust

Every important result should answer:

- Where did this come from?
- When was it published?
- When did Synoptic collect it?
- Why does it match my workspace?
- What other sources support it?
- Is it duplicated or syndicated?
- What is directly observed versus inferred?
- What may be missing?
- What provider or model generated this explanation?

The product should show uncertainty rather than invent confidence.

## 15. Exports and interoperability

Users must be able to export:

- JSON;
- CSV;
- Markdown;
- HTML;
- PDF;
- RSS/Atom feeds;
- OPML for feed lists;
- database backup;
- workspace configuration;
- source and evidence bundles.

Potential integrations:

- GitHub;
- email;
- calendars;
- task managers;
- Obsidian;
- Notion;
- Matrix;
- Slack;
- Discord;
- generic webhooks;
- local scripts and command-line tools.

Integrations must remain optional.

## 16. Accessibility and internationalisation

The UI should support:

- keyboard navigation;
- screen readers;
- high contrast;
- light and dark themes;
- responsive layouts;
- reduced motion;
- multiple languages;
- time-zone aware timestamps;
- locale-aware dates and numbers;
- right-to-left layout later.

## 17. Security requirements

- secure secret storage;
- authentication and session protection;
- role-based workspace access;
- CSRF and injection protection;
- SSRF protection for URL fetching;
- outbound request restrictions;
- safe HTML sanitisation;
- file upload validation;
- rate limits;
- audit logs;
- safe webhook handling;
- encrypted backups where configured;
- no secret leakage in error messages;
- clear separation between user-requested fetches and server administration.

## 18. Initial MVP

The MVP should be useful without paid services:

1. local single-user installation;
2. responsive web UI;
3. workspace creation;
4. RSS/Atom ingestion;
5. public webpage monitoring;
6. keyword/entity/location rules;
7. source groups;
8. deduplication;
9. relevance ranking;
10. timeline;
11. dashboard widgets;
12. item evidence view;
13. scheduled refresh;
14. email/webhook alerts;
15. Markdown/JSON/CSV export;
16. Docker deployment;
17. SQLite storage;
18. health and error view;
19. optional LLM provider configuration;
20. complete setup documentation.

## 19. Later phases

### Phase 1 — Foundation

- repository structure;
- backend API;
- frontend shell;
- database migrations;
- configuration;
- authentication;
- workspace model;
- Docker development environment;
- CI.

### Phase 2 — Free ingestion

- RSS/Atom;
- webpage fetcher;
- sitemap support;
- manual URL import;
- source registry;
- scheduler;
- retries;
- rate limits;
- source health.

### Phase 3 — Intelligence pipeline

- extraction;
- normalisation;
- canonical URLs;
- content hashes;
- deduplication;
- clustering;
- rule engine;
- relevance scoring;
- timeline.

### Phase 4 — User product

- dashboard builder;
- saved views;
- item detail;
- annotations;
- exports;
- notifications;
- search;
- filters;
- onboarding.

### Phase 5 — Optional AI

- local model support;
- BYOK LLMs;
- embeddings;
- summaries;
- multi-source briefings;
- Q&A over evidence;
- contradiction and uncertainty views;
- provider cost/usage tracking.

### Phase 6 — Connectors and scale

- GitHub;
- public datasets;
- scientific sources;
- government portals;
- email;
- webhooks;
- commercial providers;
- PostgreSQL;
- multi-user workspaces;
- desktop packaging;
- mobile/PWA improvements.

### Phase 7 — Hardening and release

- security review;
- privacy review;
- accessibility audit;
- performance tests;
- connector compliance documentation;
- backup/restore;
- upgrade and migration procedures;
- signed releases;
- public documentation;
- examples and workspace templates.

## 20. Success criteria

Synoptic is successful when a new user can:

- install it without paying for data;
- create a custom monitoring workspace in minutes;
- add free sources;
- receive useful updates;
- understand why each item was shown;
- inspect the original evidence;
- customise the dashboard;
- export their data;
- run it locally or on a headless server;
- add paid providers only when they choose;
- keep using the product if every paid provider is disabled.

## 21. Principles to protect

1. User-defined scope comes first.
2. Free functionality must be real, not a trial.
3. Paid providers are optional accelerators.
4. Evidence is more important than polished AI prose.
5. Source failures must be visible and recoverable.
6. The platform must work without a hosted control plane.
7. No hidden data lock-in.
8. No fixed conflict-news identity.
9. No invented certainty.
10. Build a durable information system, not a collection of decorative dashboard cards.

## 22. Immediate next steps

1. Replace the minimal README with a clear Synoptic product overview.
2. Create the initial application structure using the recommended stack.
3. Define the database schema and connector interface.
4. Implement one free RSS connector end to end.
5. Implement public webpage monitoring.
6. Add a minimal workspace and dashboard UI.
7. Add deterministic matching and deduplication.
8. Add evidence-linked item views.
9. Add Docker/headless deployment.
10. Add tests for ingestion, normalisation, deduplication, rules, scheduling, and exports.
11. Add optional provider configuration only after the free baseline works.
12. Revisit trademark and domain clearance before public marketing.

This document is the authoritative brainstorming baseline for Synoptic. New ideas should be added without weakening the free-first, user-defined, evidence-preserving, self-hostable product direction.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

## Sequence status

Any phases, batches, implementation orders, or rollout sequences written in this supporting document are historical or subject-specific source material. The only active implementation sequence is in [ROADMAP.md](ROADMAP.md).

End source copy.


### CAPABILITIES_AND_PRODUCT_PILLARS.md

Original source copy, synchronized from main:

# Synoptic Capability Map and Product Pillars

This document consolidates the additional capabilities required to make Synoptic a complete information, research, monitoring, verification, and publishing platform.

Synoptic must not stop at collecting feeds. It should help users discover information, understand relationships, verify claims, collaborate, take action, and publish defensible results.

## 1. Knowledge graph

Synoptic should connect:

- people;
- organisations;
- companies;
- products;
- technologies;
- places;
- countries;
- incidents;
- events;
- ideas;
- documents;
- videos;
- audio;
- images;
- claims;
- sources;
- projects;
- repositories;
- research questions.

The graph should support:

- entity pages;
- relationships;
- aliases;
- historical changes;
- source-backed relationships;
- confidence;
- relationship timelines;
- user corrections;
- graph visualisation;
- search and filtering.

No relationship should be presented as fact without evidence or a clear indication that it is inferred.

## 2. Event and incident engine

Synoptic should detect when multiple observations describe the same event.

The event engine should:

- cluster related observations;
- identify first reports;
- track updates;
- maintain chronology;
- detect changes in status;
- identify affected entities and locations;
- record source agreement and disagreement;
- attach evidence;
- identify stale or superseded claims;
- create an incident workspace when requested;
- close or archive incidents without destroying history.

An event may be created automatically as a suggestion, but users must control whether it becomes a formal incident.

## 3. Verification system

Every important item, claim, and event should have a verification view.

The verification view should show:

- original source;
- publication time;
- collection time;
- source type;
- first known appearance;
- related sources;
- corroborating sources;
- contradicting sources;
- source history;
- content changes;
- evidence location;
- confidence;
- uncertainty;
- reviewer notes;
- whether the claim is extracted, inferred, user-entered, or unresolved.

Verification must not be reduced to a simplistic numerical score. The evidence behind the assessment matters more than a single label.

## 4. Automatic source discovery

Synoptic should discover sources from a user's natural-language request.

The discovery process should:

1. parse the user's intent;
2. extract topics, entities, locations, dates, and relationships;
3. expand terminology and aliases;
4. identify relevant source classes;
5. search public catalogs and direct source links;
6. discover RSS, Atom, JSON, sitemaps, channels, podcasts, repositories, papers, datasets, and official pages;
7. score source candidates;
8. recommend or automatically add high-confidence sources;
9. show why each source was chosen;
10. allow the user to approve, remove, or replace sources.

The system must never silently add an unknown paid provider or hide source limitations.

## 5. Rules and automation engine

Users should be able to define rules in plain language or an advanced rule editor.

Examples:

- alert me when this company is mentioned;
- ignore these sources;
- notify me when this page changes;
- create an incident when three independent sources report the same event;
- alert me when a tracked topic appears in a video transcript;
- generate a daily briefing;
- save all items mentioning this entity;
- send high-priority items to a webhook;
- open a research task when a claim is contradicted;
- pause alerts during a defined time period;
- escalate an item if it remains unresolved.

Rules should support:

- keyword and phrase matching;
- Boolean logic;
- entity matching;
- location matching;
- source matching;
- modality matching;
- time windows;
- event thresholds;
- confidence thresholds;
- inclusion and exclusion rules;
- actions;
- schedules;
- user feedback.

Automation must be observable. Every triggered rule should show what caused it and what action was taken.

## 6. Research workspace

A research workspace should include:

- research questions;
- source inbox;
- saved evidence;
- notes;
- annotations;
- claims;
- hypotheses;
- timelines;
- entities;
- relationships;
- contradictions;
- tasks;
- review states;
- citations;
- report drafts;
- exports.

Research workspaces should support both manual and assisted research. AI can help with discovery, extraction, transcription, comparison, and drafting, but the original material remains authoritative.

## 7. Collaboration

Synoptic should support individual and team work.

Collaboration features should include:

- shared workspaces;
- roles and permissions;
- workspace invitations;
- reviewer assignments;
- comments;
- mentions;
- evidence review;
- claim approval;
- report approval;
- task assignments;
- activity history;
- version history;
- audit logs;
- private notes;
- publication permissions.

Suggested roles:

- owner;
- administrator;
- researcher;
- reviewer;
- contributor;
- viewer;
- source recipient;
- external guest.

Sensitive whistleblowing workspaces require stricter roles and isolated tenant boundaries.

## 8. Reports and publishing

Users should be able to produce:

- Markdown reports;
- HTML reports;
- PDF reports;
- briefing documents;
- timelines;
- evidence bundles;
- source lists;
- annotated documents;
- JSON exports;
- CSV exports;
- public dashboards;
- private briefings;
- recurring digests;
- machine-readable feeds.

Publishing must be deliberate. Nothing from a private workspace or whistleblowing case should become public automatically.

Reports should preserve:

- citations;
- evidence links;
- timestamps;
- source identity;
- confidence;
- uncertainty;
- generated-content labels;
- revision history.

## 9. Offline and intermittent connectivity

Synoptic should work when connectivity is unreliable or restricted.

Required capabilities:

- local cache;
- offline search;
- offline annotations;
- local timelines;
- encrypted exports;
- delayed synchronisation;
- queued uploads;
- remote collectors;
- resumable transfers;
- source staleness indicators;
- conflict resolution;
- local-only workspaces.

The user must be able to continue researching with already-collected material even when every external source is unavailable.

## 10. Plugin ecosystem

Synoptic should have a documented plugin interface.

Plugins may provide:

- source connectors;
- media processors;
- document parsers;
- OCR engines;
- speech-to-text engines;
- entity extractors;
- enrichment services;
- local models;
- external providers;
- alert destinations;
- dashboard widgets;
- export formats;
- automation actions;
- visualisations;
- command-line tools.

Plugins must declare:

- permissions;
- network access;
- files accessed;
- credentials required;
- data retained;
- output types;
- licensing;
- version compatibility.

Users must be able to disable, remove, and inspect plugins.

## 11. Personal data sources

Synoptic should support user-controlled personal sources:

- browser bookmarks;
- browser extension captures;
- email;
- newsletters;
- calendars;
- notes;
- local folders;
- saved files;
- task systems;
- chat exports;
- reading lists;
- personal databases;
- command-line imports.

Personal sources must remain private by default and must not be sent to external AI providers without explicit configuration.

## 12. Local AI

AI must remain optional.

Synoptic should support local models for:

- summarisation;
- classification;
- embeddings;
- entity extraction;
- OCR;
- translation;
- transcription;
- image analysis;
- video analysis;
- report drafting;
- question answering over local evidence.

The platform must continue to work with AI disabled using deterministic ingestion, matching, indexing, search, deduplication, timelines, and exports.

External model providers must use explicit user-supplied credentials and display the provider used for each operation.

## 13. Source quality controls

Synoptic should help users understand source quality without pretending to produce objective truth.

Source controls should include:

- first-party versus secondary-source labels;
- publisher identity;
- source transparency;
- geographic scope;
- language;
- update history;
- correction history where available;
- technical reliability;
- duplicate and syndication detection;
- source diversity;
- user feedback;
- source-specific access limitations;
- known paywall or authentication requirements.

The platform should avoid allowing one high-volume source to dominate simply because it publishes more frequently.

## 14. Privacy-preserving profiles

Synoptic should separate different identities and contexts.

Possible profiles:

- personal;
- professional;
- research;
- anonymous research;
- whistleblowing recipient;
- team;
- public publisher.

Each profile should have separate:

- credentials;
- source history;
- alerts;
- preferences;
- workspaces;
- exports;
- telemetry settings;
- retention policies.

A user should be able to create a private research workspace without exposing the subject of their research to a central service.

## 15. Public and private publishing

A workspace may be:

- private;
- shared with selected collaborators;
- shared with an organisation;
- published as a read-only dashboard;
- published as a recurring report;
- exposed through an API;
- exported as a static evidence package.

Public publishing must allow the owner to select exactly what is exposed:

- sources;
- items;
- summaries;
- evidence;
- names;
- locations;
- timestamps;
- annotations;
- attachments.

Private source material and whistleblower identity must never be included accidentally.

## 16. Notifications and actionability

Synoptic should not only inform users; it should help them act.

Notification channels may include:

- in-app;
- email;
- desktop notifications;
- webhooks;
- Matrix;
- Slack;
- Discord;
- task systems;
- calendar events;
- local scripts.

Notifications should support:

- immediate alerts;
- batched alerts;
- daily briefings;
- weekly briefings;
- quiet hours;
- escalation;
- acknowledgement;
- snoozing;
- deduplication;
- severity;
- evidence links;
- direct links to the relevant workspace or research question.

## 17. Security and governance

The platform requires:

- secure credential storage;
- workspace isolation;
- role-based permissions;
- audit logs;
- encryption;
- safe file handling;
- SSRF protection;
- outbound request controls;
- secret redaction;
- retention policies;
- backup controls;
- deletion workflows;
- plugin permissions;
- source-route visibility;
- incident response procedures.

High-risk modes such as whistleblowing require separate infrastructure, threat modelling, independent audits, and no claims of perfect anonymity.

## 18. Implementation order

Before the dashboard, implement:

1. universal observation and evidence model;
2. connector interface and registry;
3. source discovery engine;
4. scheduler and job system;
5. source health and access-resilience layer;
6. event and clustering engine;
7. entity and relationship model;
8. Follow, Research, Incident, Field, and Idea models;
9. claims, annotations, timelines, and contradictions;
10. rules and automation;
11. alerts and recurring briefings;
12. secure exports;
13. local document and media ingestion;
14. collaboration and permissions;
15. whistleblowing isolation;
16. plugin interface;
17. comprehensive tests and migration tooling;
18. dashboard and visual workspace.

## 19. Complete product definition

Synoptic should become:

> A user-controlled system for discovering, monitoring, researching, verifying, organising, collaborating on, and publishing information from any source or medium.

It should work for a single person, a research team, a newsroom, an NGO, a company, a public-interest organisation, or a self-hosted private installation.

It must remain:

- free-first;
- self-hostable;
- evidence-preserving;
- modality-neutral;
- source-agnostic;
- extensible;
- privacy-conscious;
- usable without paid APIs;
- useful without AI;
- transparent about uncertainty;
- resilient when networks or sources fail.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

End source copy.


### CONFLICT_SITUATIONAL_AWARENESS.md

Original source copy, synchronized from main:

# Conflict Situational Awareness Mode

Synoptic may provide public-source situational awareness for users operating in unstable, conflict-affected, disaster-affected, or restricted environments.

The purpose is to help a user understand their surroundings and make informed personal, journalistic, humanitarian, logistical, or organisational decisions.

It is not a targeting, strike-planning, or combat-command system.

## Intended users

- journalists;
- humanitarian workers;
- civilian travellers;
- researchers;
- emergency responders;
- aid organisations;
- local communities;
- security and risk teams;
- authorised personnel seeking non-operational situational awareness.

## User question

A user should be able to ask:

- What is happening around me?
- Which incidents were recently reported?
- Which roads, crossings, airports, or services are disrupted?
- What hazards have been reported?
- Which actors are publicly associated with the area?
- How old and reliable is each report?
- What official advisories apply?
- Where are hospitals, shelters, aid points, and communications?
- What information is missing or contradictory?
- What has changed since my last update?

## Area and route awareness

The user can define:

- current area;
- destination;
- route;
- radius;
- country or region;
- points of interest;
- operating area;
- places to monitor;
- time window.

Synoptic can then show:

- recent public incidents;
- official warnings;
- road and border status;
- service availability;
- weather and natural hazards;
- communications status;
- public infrastructure changes;
- humanitarian developments;
- source coverage;
- uncertainty and staleness.

Any route presentation must be based on public closures, official advisories, mapped hazards, and user-defined constraints. It must not optimise combat movement, evasion, attack, or engagement.

## Conflict overview

The platform may show:

- broad areas where conflict incidents have been reported;
- delayed event locations;
- historical changes;
- public descriptions of actors and factions;
- publicly reported areas of influence at coarse resolution;
- event types;
- civilian impact;
- infrastructure damage;
- displacement;
- humanitarian access;
- source disagreement.

The default should avoid publishing precise, current locations of vulnerable people, units, facilities, or sensitive infrastructure.

## Risk layers

Possible layers include:

- armed-conflict incidents;
- explosions or reported attacks;
- civil unrest;
- crime;
- abduction or kidnapping warnings;
- unexploded ordnance and mine warnings;
- wildfire;
- flood;
- earthquake;
- storm;
- disease outbreaks;
- infrastructure failures;
- power and water disruptions;
- communications outages;
- road and bridge closures;
- border and checkpoint status where publicly verified;
- official travel advisories;
- medical access;
- shelter availability.

Every layer must display:

- source;
- collection time;
- event time;
- confidence;
- geographic precision;
- last verification;
- status;
- known limitations.

## Decision-support brief

For a selected area or journey, Synoptic should create a brief containing:

- current situation;
- recent changes;
- major reported risks;
- affected services;
- official advisories;
- source diversity;
- conflicting information;
- data gaps;
- map;
- timeline;
- emergency contacts;
- hospitals and shelters;
- communications options;
- last update time.

It must not state that an area or route is safe. It should state what is known, what is uncertain, and what has not been verified.

## Private and secure workspaces

Organisations may require private situational-awareness workspaces with:

- role-based access;
- MFA;
- hardware security keys;
- encryption;
- tenant isolation;
- audit logs;
- secure exports;
- revocable access;
- device/session management;
- controlled source lists;
- remote wipe of local caches;
- offline encrypted packages.

These controls protect the workspace and its users. They do not add tactical combat functionality.

## Alerts

Users may receive alerts for:

- new incidents near a chosen area;
- official warnings;
- route or border changes;
- service closures;
- weather or natural hazards;
- communications changes;
- humanitarian updates;
- source contradictions;
- data becoming stale.

Alerts must include:

- what changed;
- where;
- when;
- source;
- confidence;
- expected impact;
- link to evidence.

## Offline and restricted-connectivity operation

The mode should support:

- offline maps;
- cached advisories;
- delayed synchronisation;
- low-bandwidth text mode;
- compressed media;
- SMS or email gateways where configured;
- remote collectors;
- alternate network routes;
- queued reports;
- local encrypted storage.

## Explicit exclusions

This mode must not provide:

- target selection;
- strike planning;
- weapon employment;
- combat route optimisation;
- real-time tactical unit tracking;
- engagement recommendations;
- attack timing;
- battlefield command and control;
- assistance evading detection during combat;
- unauthorised access to restricted systems.

## Product definition

Conflict Situational Awareness Mode helps users understand a changing environment and make informed decisions from public, user-provided, and authorised sources while preserving provenance, uncertainty, and data age.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

End source copy.


### DASHBOARD_MODES.md

Original source copy, synchronized from main:

# Synoptic Dashboard Modes

Synoptic will provide three dashboard tabs that operate on the same workspace data.

The tabs are different ways to understand the same information. They are not separate products, databases, or collection systems.

## Tab 1: Command Center

Purpose: maximum situational awareness and fast monitoring.

Best for:

- live monitoring;
- active incidents;
- operations;
- alerts;
- rapidly changing subjects;
- high-volume source collections.

Primary panels:

- evidence stream;
- event and alert queue;
- tracked-topic metrics;
- active alerts;
- live sources;
- source health;
- priority filters;
- key-development timeline;
- processing status;
- ingestion failures.

Characteristics:

- dense layout;
- compact cards;
- priority and severity markers;
- fast filters;
- real-time updates;
- visible system health;
- minimal writing space;
- direct links to evidence.

## Tab 2: Research Desk

Purpose: deep investigation, analysis, comparison, and writing.

Best for:

- research projects;
- OSINT investigations;
- academic work;
- incident analysis;
- claim verification;
- building reports;
- collaborative review.

Primary panels:

- project tree;
- research questions;
- claims;
- evidence;
- citations;
- source inspector;
- timeline;
- notes;
- contradictions;
- tasks;
- draft report;
- entity relationships.

Characteristics:

- spacious reading layout;
- evidence-first cards;
- annotation tools;
- source provenance;
- claim status;
- side-by-side comparison;
- reviewer comments;
- report drafting.

## Tab 3: Modular World View

Purpose: a flexible overview that users can configure into any workspace.

Best for:

- first-run World Now;
- broad fields;
- personal monitoring;
- mixed-media workspaces;
- executive overview;
- local-area views;
- technology or market monitoring.

Available widgets:

- world or local map;
- latest activity;
- live video/audio source;
- topic activity;
- source grid;
- entity activity;
- timeline;
- trend chart;
- alert list;
- watchlist;
- source health;
- saved searches;
- briefing;
- research questions;
- event clusters;
- media gallery;
- document activity.

Characteristics:

- draggable widgets;
- resizable panels;
- saved layouts;
- user-defined columns;
- optional map;
- multiple live sources;
- broad overview;
- widgets can be added, removed, duplicated, or hidden.

## Shared workspace state

All tabs share:

- workspace;
- sources;
- source groups;
- observations;
- evidence;
- entities;
- topics;
- events;
- incidents;
- claims;
- annotations;
- timelines;
- alerts;
- saved searches;
- filters;
- permissions;
- notes;
- tasks;
- reports.

Changing a filter in one tab may optionally carry across the other tabs. Users can choose whether filters are:

- workspace-wide;
- tab-specific;
- view-specific;
- temporary.

## Tab bar

The primary workspace navigation should show:

- Command Center;
- Research Desk;
- World View.

Additional workspace navigation may include:

- Sources;
- Entities;
- Timeline;
- Evidence;
- Reports;
- Alerts;
- Settings.

The active tab must always be visible. The interface should remember the last selected tab for each workspace.

## URL and sharing behavior

Each view should have a stable URL:

- /workspace/:id/command
- /workspace/:id/research
- /workspace/:id/world

Users should be able to share a specific view when permissions allow it.

Public dashboards may expose only the World View or a deliberately published Command Center. Research Desk should be private by default because it may contain working notes, hypotheses, and sensitive evidence.

## Responsive behavior

On desktop:

- tabs are visible in the workspace header;
- panels use multi-column layouts;
- widgets can be resized and rearranged.

On tablet:

- secondary panels collapse into drawers;
- the central content remains primary;
- Command Center can switch between two-column and single-column modes.

On phone:

- tabs remain accessible;
- panels become stacked cards;
- the user can prioritise a compact feed, alerts, timeline, or live source;
- Research Desk uses bottom sheets for evidence and source inspection;
- Modular World View uses a vertical widget stream.

## Customisation

Users can:

- change the default tab;
- save a layout per workspace;
- save multiple named layouts;
- duplicate a layout;
- share a layout;
- import a layout;
- reset a layout;
- pin widgets;
- hide widgets;
- resize widgets;
- change density;
- choose light or dark theme;
- set compact or comfortable reading mode.

## Design rule

The three tabs must feel like three working modes of one serious platform:

- Command Center shows what requires attention now.
- Research Desk helps understand and verify.
- Modular World View lets the user shape the overview.

No information should be trapped in one tab. Every item must be reachable through search, evidence, and the relevant workspace views.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

End source copy.


### DISCOVERY_AND_FIRST_RUN.md

Original source copy, synchronized from main:

# Source Discovery and First-Run Experience

## Product requirement

Synoptic must automatically discover and assemble relevant sources and material based on what a user wants to follow or research.

The user should not need to know the names of feeds, publishers, APIs, channels, or databases before getting started.

The user can say:

- “Keep me updated on battery technology.”
- “Research this incident.”
- “Follow AI coding tools.”
- “Track what is happening in my city.”
- “Follow this scientific field.”
- “Watch this company and its competitors.”
- “Research this idea across articles, videos, podcasts, and papers.”

Synoptic translates that request into a transparent monitoring and research configuration.

## Intent-to-source discovery

When the user defines a subject, Synoptic should:

1. identify the subject type;
2. extract topics, entities, locations, dates, and relationships;
3. expand terminology with synonyms, abbreviations, translations, and related concepts;
4. identify useful source classes;
5. discover candidate sources;
6. score candidates for relevance, authority, freshness, diversity, accessibility, and duplication;
7. automatically add safe high-confidence sources;
8. recommend uncertain sources for user approval;
9. show the user what was added and why;
10. begin collection immediately.

The system must never silently add opaque or paid sources.

Each discovered source should show:

- name;
- URL;
- source type;
- modality;
- language;
- geographic scope;
- reason it was selected;
- expected update frequency;
- access requirements;
- licensing or availability notes;
- whether it is automatically followed or awaiting approval.

## Discovery layers

### Layer 1: direct source discovery

- RSS and Atom autodiscovery;
- HTML link tags;
- sitemap discovery;
- JSON feeds;
- podcast feeds;
- YouTube channels and playlists;
- public publisher pages;
- official organisation pages;
- public repository pages;
- public scientific repositories;
- government portals;
- public datasets.

### Layer 2: source catalogs

Synoptic can maintain an editable catalog of public sources organised by:

- topic;
- country;
- language;
- source type;
- modality;
- organisation;
- field;
- reliability metadata;
- update frequency.

The catalog must be inspectable, exportable, and replaceable. It must not be the only way to use Synoptic.

### Layer 3: public search and indexes

Optional connectors may use:

- public search feeds;
- news indexes;
- web search APIs;
- academic indexes;
- repository search;
- video search;
- podcast search;
- user-provided search providers.

Paid search providers must be optional. The free baseline should still discover sources through direct URLs, public feeds, catalogs, and source-provided links.

### Layer 4: related-source discovery

Once a user follows a source, Synoptic can identify:

- linked sources;
- cited sources;
- referenced organisations;
- related feeds;
- related channels;
- related podcasts;
- related repositories;
- recurring authors;
- related terminology.

The user should be able to accept or reject these suggestions.

### Layer 5: user-provided material

Users can supply:

- a URL;
- a file;
- a folder;
- a feed;
- a channel;
- a newsletter;
- an API;
- a repository;
- a webhook;
- a live source;
- a note or question.

User-provided material has priority over automatic discovery.

## Source selection and ranking

Source ranking should consider:

- direct relevance to the user's request;
- authority and first-party status;
- source transparency;
- geographic and language relevance;
- freshness;
- update frequency;
- source stability;
- duplicate coverage;
- diversity of perspectives;
- accessibility;
- licensing and access constraints;
- user feedback;
- previous usefulness.

No single source should dominate an automatically created workspace merely because it publishes frequently.

The system should deliberately include a useful mixture of:

- first-party sources;
- specialist sources;
- independent reporting;
- primary documents;
- research sources;
- local sources;
- different geographic perspectives where applicable.

## First-run experience

On first launch, Synoptic should show useful information immediately while still asking the user what they care about.

### Step 1: useful default

Create a temporary or permanent starter workspace called **World Now**.

It contains:

- major current global events;
- a continuously updated world activity feed;
- important developments by region;
- source diversity indicators;
- a live media panel;
- a short explanation of how events were ranked;
- a clear link to customise or replace the workspace.

### Step 2: personalisation

Ask the user what they want to follow:

- subjects;
- locations;
- languages;
- fields;
- organisations;
- people;
- technologies;
- projects;
- incidents;
- preferred source types;
- preferred media types;
- update frequency;
- alert intensity.

The user can skip this and continue with World Now.

### Step 3: automatic source assembly

Synoptic discovers and adds an initial source set based on the user's answers.

The user sees a review screen:

- sources automatically selected;
- sources recommended;
- sources requiring credentials;
- sources unavailable in the user's region;
- paid providers, clearly marked;
- free alternatives;
- source diversity summary.

### Step 4: first collection

Synoptic begins collecting immediately and shows:

- collection progress;
- active sources;
- source failures;
- first matching items;
- why each item was selected;
- when the next update will occur.

## World Now event ranking

“Most important events in the world” must not be treated as an unexplained editorial truth.

The default ranking should combine signals such as:

- recency;
- number of independent sources;
- source authority;
- geographic impact;
- number of affected entities;
- event velocity;
- official confirmations;
- persistence across time;
- user locale;
- source diversity;
- public-interest indicators;
- corroboration;
- uncertainty.

The UI must label this as a generated ranking and allow the user to change the weighting.

The default view should include regional diversity so that the most frequently published English-language stories do not completely define the world view.

Possible default sections:

- World overview;
- Europe;
- Middle East;
- Africa;
- Asia-Pacific;
- Americas;
- Economy and markets;
- Science and technology;
- Climate and environment;
- Health;
- Culture and society.

The user can remove, reorder, rename, or replace every section.

## Live media

The first-run dashboard may include a live media panel, but Synoptic must treat live video and audio as external sources with their own rights and availability.

For an official broadcaster such as Al Jazeera, the safest default behavior is:

- link to the broadcaster's official live page;
- use an officially authorised player or embed only where permitted;
- preserve the source identity and branding;
- show regional availability;
- do not copy, restream, record, scrape, or redistribute the broadcast;
- do not assume the stream is available in every country;
- provide alternative official live sources where available;
- allow the user to remove or replace the live source.

Al Jazeera currently provides an official live page and a separate live audio page, but its terms restrict unauthorised copying, scraping, redistribution, and framing. Synoptic should therefore use an official link or explicitly authorised integration rather than attempting to proxy or restream the broadcast.

The live panel should support a generic provider model:

- provider name;
- official URL;
- player/embed URL only when authorised;
- modality;
- language;
- region availability;
- current status;
- schedule;
- fallback sources;
- user enable/disable state.

A default source such as Al Jazeera is an example of a useful starter source, not a permanent editorial commitment or a product dependency.

## Default source diversity

World Now should not depend on one broadcaster.

A balanced starter configuration should be able to include:

- international broadcasters;
- public broadcasters;
- official government and institutional sources;
- wire and press sources where accessible;
- regional publishers;
- local sources;
- scientific and data sources;
- public emergency and weather services;
- official live audio/video sources.

Some sources may be unavailable because of licensing, geography, paywalls, or API requirements. Synoptic should show this clearly and offer alternatives.

## Automatic follow after discovery

When the user accepts a source set, Synoptic creates a follow configuration with:

- generated query;
- source list;
- topic list;
- entity list;
- location list;
- exclusions;
- modality preferences;
- alert rules;
- update schedule;
- source-discovery history.

The user can edit every part of it.

Automatic discovery should remain active. If Synoptic finds a strong new source later, it should recommend it instead of silently subscribing unless the user has explicitly enabled automatic source addition.

## Failure behavior

If automatic discovery cannot find enough sources:

- explain what was searched;
- show the sources that were found;
- identify missing source classes;
- offer manual URL/feed entry;
- suggest optional provider keys;
- keep the workspace functional with the available sources.

If one source fails:

- preserve existing data;
- mark the source degraded;
- retry according to policy;
- show the failure;
- continue processing every other source.

## Acceptance criteria

The first-run experience is successful when a user can:

1. open Synoptic and see a useful global overview;
2. watch or open an official live source;
3. describe a subject in natural language;
4. receive automatically discovered source recommendations;
5. understand why each source was chosen;
6. start collecting without a paid account or API key;
7. customise the source set;
8. follow the subject continuously;
9. switch into research mode;
10. inspect the original evidence behind every important result.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

End source copy.


### FIELD_AND_EMERGENCY_MODE.md

Original source copy, synchronized from main:

# Synoptic Field and Emergency Mode

Synoptic should provide a dedicated operating mode for people living, working, researching, or responding in:

- war zones;
- disaster zones;
- conflict-affected areas;
- areas under occupation or blockade;
- regions with censorship or network disruption;
- refugee and displacement settings;
- wildfire, flood, earthquake, storm, or volcanic-risk areas;
- public-health emergencies;
- infrastructure failures;
- remote or low-connectivity areas.

This mode must be useful to civilians, local communities, journalists, humanitarian workers, researchers, emergency coordinators, and trusted organisations.

It must not present itself as a guaranteed safety system. Every alert and status must show its source, age, confidence, and limitations.

## 1. Field mode interface

Field Mode should provide a fast, low-bandwidth interface with:

- current alerts;
- local map;
- last known source update;
- incident timeline;
- safe-service directory;
- route and road status;
- shelter and aid locations;
- medical facilities;
- water and food points;
- power and communications status;
- live audio/video sources;
- community reports;
- offline data status;
- battery and bandwidth mode;
- emergency contacts;
- language switcher;
- one-tap report submission.

The interface must remain usable on older phones and small screens.

## 2. Low-bandwidth and offline-first operation

Field Mode should work when connectivity is slow, expensive, intermittent, or absent.

Required capabilities:

- text-first mode;
- compressed images;
- optional video loading;
- audio-only mode;
- progressive synchronisation;
- resumable downloads;
- queued submissions;
- local encrypted cache;
- offline maps;
- offline source lists;
- offline alerts;
- offline notes;
- delayed evidence upload;
- local search;
- battery-saving mode;
- data-budget controls;
- Wi-Fi-only media option;
- source priority settings.

The user must see whether information is:

- live;
- recently synced;
- stale;
- cached;
- incomplete;
- awaiting verification.

## 3. Emergency alerts

Synoptic should support standards and sources used for public warnings.

It should ingest:

- Common Alerting Protocol feeds;
- national and local emergency alerts;
- weather warnings;
- earthquake and tsunami alerts;
- wildfire alerts;
- volcanic activity;
- public-health alerts;
- power and infrastructure alerts;
- transport closures;
- humanitarian coordination notices;
- evacuation notices.

CAP is designed as a general format for all-hazard public warnings and can be delivered over multiple networks. Synoptic should use it where official feeds are available. genui{"refs":["turn154197419search8","turn154197419search11"]}

Every alert should show:

- issuing authority;
- alert type;
- severity;
- urgency;
- certainty;
- affected area;
- effective time;
- expiry time;
- action guidance;
- original alert;
- collection time;
- update history.

Synoptic must not invent evacuation or safety instructions. It may present official instructions, user-created notes, and clearly labelled analysis separately.

## 4. Local map and essential services

The map should work offline where licensing permits.

Useful layers include:

- roads and bridges;
- closures;
- hospitals and clinics;
- shelters;
- pharmacies;
- water points;
- food distribution;
- fuel;
- power facilities;
- communications points;
- schools;
- public buildings;
- checkpoints where publicly and safely documented;
- damaged infrastructure;
- flood and fire zones;
- evacuation areas;
- landmine or danger warnings where verified by an authorised source;
- humanitarian facilities;
- community resources.

Each location should show:

- source;
- last verification;
- operating status;
- opening times;
- accessibility;
- reported capacity where available;
- confidence;
- whether the information is official, humanitarian, community-reported, or inferred.

Maps should avoid exposing sensitive locations that could endanger civilians, shelters, medical staff, or aid workers. Sensitive layers should require explicit user or organisation configuration.

## 5. Community reporting

Users should be able to submit:

- incident reports;
- requests for assistance;
- road closures;
- missing services;
- damaged infrastructure;
- available supplies;
- medical needs;
- shelter capacity;
- missing-person information where appropriate;
- eyewitness observations;
- photos, audio, video, and documents.

Reports should support:

- text;
- voice;
- images;
- video;
- location;
- approximate location;
- time;
- category;
- urgency;
- language;
- anonymous or identified submission;
- follow-up;
- delayed upload;
- low-bandwidth submission.

Community reports must be labelled as reports, not facts, until verified.

## 6. Verification and corroboration

Field conditions create fast-moving rumours and incomplete data.

Synoptic should show:

- number of independent reports;
- source types;
- time consistency;
- location consistency;
- first report;
- official confirmation;
- humanitarian confirmation;
- conflicting reports;
- stale reports;
- user corrections;
- verification status.

Possible statuses:

- unverified;
- reported by one source;
- corroborated;
- officially confirmed;
- disputed;
- outdated;
- resolved;
- false or retracted according to documented evidence.

The system must preserve the underlying reports and explain status changes.

## 7. Humanitarian information

Synoptic should support public humanitarian sources such as:

- ReliefWeb;
- GDACS;
- OCHA feeds and reports;
- humanitarian situation reports;
- public response maps;
- public NGO updates;
- shelter and service directories;
- public logistics notices;
- public health information;
- public displacement information;
- open mapping projects.

ReliefWeb provides programmatic access to humanitarian reports and disaster-related data through an API, subject to its reuse terms. GDACS provides disaster notifications, coordination information, and mapping-related services. genui{"refs":["turn154197419search0","turn154197419search2"]}

Synoptic should preserve source attribution and respect each provider's terms.

## 8. Open mapping and local map improvement

Synoptic should support open mapping workflows:

- import open geospatial data;
- use offline map packages;
- compare map versions;
- accept local corrections;
- record who changed a map layer;
- export mapping tasks;
- link map changes to evidence;
- integrate with humanitarian mapping projects where permitted.

Humanitarian OpenStreetMap work demonstrates the value of rapidly improving roads, buildings, and essential-service mapping in areas where data is incomplete or outdated. genui{"citation":{"ref":"turn154197419search4"}}

## 9. Communications resilience

Field Mode should support multiple communication routes:

- normal internet;
- alternate proxy or relay;
- remote collectors;
- Tor where appropriate;
- SMS gateway;
- email;
- radio or radio-feed metadata;
- mesh or local network integrations;
- delayed synchronisation;
- USB or local file transfer;
- QR-based transfer of small signed data packages.

Any offline or mesh feature should make clear whether data is current, delayed, or locally generated.

## 10. Secure reporting and whistleblowing

Field Mode should connect to the secure whistleblowing system when an organisation enables it.

Use cases include:

- reporting abuses;
- documenting attacks;
- reporting corruption;
- submitting evidence to journalists or NGOs;
- reporting missing services;
- providing confidential humanitarian information.

Secure reports must be isolated from public maps and ordinary dashboards until a trusted recipient deliberately publishes or shares them.

## 11. Live media and local information

Field Mode should allow users to follow:

- official broadcasters;
- local radio;
- emergency radio;
- public service announcements;
- livestreams;
- local community channels;
- humanitarian briefings;
- audio-only feeds;
- caption and transcript sources.

Live media should be presented with source, location, language, programme, status, and last-check information.

When embedding is not permitted, Synoptic should provide an official link.

## 12. Language and accessibility

Field Mode should prioritise:

- local-language interfaces;
- translation;
- original-language display;
- voice input;
- text-to-speech;
- captions;
- large text;
- high contrast;
- simple navigation;
- icon and text combinations;
- screen-reader support;
- right-to-left languages;
- transliteration where useful.

Translations must be marked as translations and must not replace the original alert.

## 13. Personal safety and location handling

Field Mode must give users control over location precision.

Location options:

- exact;
- approximate;
- neighbourhood;
- city;
- region;
- hidden;
- no location.

The system should never automatically publish a user's current location.

A user may create a private check-in or status record, but it should remain private unless explicitly shared.

## 14. Operational coordination

Trusted organisations may use private Field workspaces for:

- needs assessments;
- task assignments;
- supply coordination;
- shelter capacity;
- medical resource tracking;
- volunteer coordination;
- incident updates;
- source review;
- map corrections;
- situation reports.

Coordination workspaces should support roles, assignments, approvals, audit history, and export.

## 15. Field reports and briefings

Synoptic should generate:

- local situation reports;
- incident briefings;
- map-based reports;
- needs summaries;
- service availability reports;
- source and evidence packages;
- change reports;
- morning and evening briefings;
- offline printable reports.

Reports must include:

- collection time;
- data age;
- source list;
- uncertainty;
- gaps;
- affected area;
- open questions;
- actions only when explicitly sourced or user-entered.

## 16. Safety boundaries

Synoptic must not claim:

- that an area is safe;
- that a route is safe;
- that an alert is complete;
- that a community report is verified without evidence;
- that a source is trustworthy solely because it is popular;
- that an absent alert means an absent danger.

The correct language is:

- “No current alert was found from configured sources.”
- “This information was last updated at…”
- “This report is unverified.”
- “Sources disagree.”
- “Coverage is incomplete.”
- “Follow official local instructions where available.”

## 17. Acceptance criteria

Field Mode is useful when a user can:

1. open a low-bandwidth local overview;
2. receive official alerts;
3. see the source and age of every alert;
4. access cached maps and service information offline;
5. submit reports with delayed synchronisation;
6. view community reports separately from verified information;
7. follow local audio, video, radio, and public feeds;
8. use local languages and accessible controls;
9. configure exact or approximate location sharing;
10. use alternate access routes when networks are restricted;
11. create a secure report when necessary;
12. export a current situation package;
13. understand uncertainty and data gaps;
14. continue working when external sources are temporarily unavailable.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

End source copy.


### FRESHRSS_ASSESSMENT.md

Original source copy, synchronized from main:

# FreshRSS Assessment for Synoptic

## Executive conclusion

FreshRSS is a strong reference for the ingestion foundation of Synoptic, but it is not the product we are building.

FreshRSS is a lightweight, self-hosted feed reader. Synoptic is a user-defined intelligence, research, monitoring, evidence, and situational-awareness workspace that can follow anything: feeds, websites, documents, videos, audio, images, APIs, repositories, live sources, local files, and user-provided material.

We should borrow FreshRSS's engineering discipline and mature ingestion patterns without turning Synoptic into an RSS-only application or forking its PHP codebase.

## What FreshRSS demonstrates well

FreshRSS provides a useful reference for:

- Free and self-hosted deployment.
- Low resource consumption and operation on modest hardware.
- SQLite-first installations with other database options for larger deployments.
- Feed discovery, subscription management, grouping, tagging, and reading state.
- RSS and Atom aggregation.
- WebSub-style push updates, reducing unnecessary polling.
- XPath-based scraping when a website does not expose a feed.
- JSON-based source documents.
- OPML import and export.
- Reader APIs for mobile and offline clients.
- CLI administration and automation.
- Extensions instead of hard-coding every integration into the core.
- Multi-user installation and access modes.
- Resharing collected material as HTML, RSS, JSON, or OPML.
- Clear deployment and security documentation.
- A practical small-server and Raspberry Pi mindset.

FreshRSS documents a particularly relevant principle for Synoptic: a useful aggregation system can run on inexpensive hardware, with SQLite and a standard web server, while still supporting a much larger feed collection when required.

## What Synoptic should reuse

### 1. A source onboarding flow

Synoptic should make adding a source as easy as adding a feed in FreshRSS:

1. The user pastes a URL, search phrase, topic, entity, incident, location, channel, repository, or document.
2. Synoptic identifies possible source types.
3. It auto-discovers RSS, Atom, JSON feeds, sitemaps, WebSub endpoints, APIs, video channels, and relevant pages.
4. The user sees the proposed sources before activation.
5. The user can accept all, select individual sources, or edit the source definition.
6. Synoptic begins collecting observations and reports health immediately.

The user should never need to understand the difference between RSS, HTML scraping, APIs, and video metadata to get started.

### 2. A generic generated-feed connector

FreshRSS's XPath approach should become one part of a broader Synoptic page connector.

A generated source definition should support:

- URL and request method.
- CSS or XPath selectors.
- Title, author, timestamp, summary, URL, image, video, audio, and location fields.
- Pagination or sitemap traversal.
- JSONPath extraction for JSON documents.
- Deduplication keys.
- Rate limits and cache duration.
- Change detection.
- Manual preview and test extraction.
- Versioned extraction rules.
- Fallback selectors when a page changes.

This gives Synoptic a useful no-API path for public websites while keeping the result as structured observations rather than pretending every page is an RSS feed.

### 3. Push plus polling

Synoptic should use a source-specific update strategy:

| Source capability | Preferred mode | Fallback |
| --- | --- | --- |
| WebSub or equivalent push | Push subscription | Scheduled polling |
| Official API | API polling with cursors | Backoff and retry |
| RSS or Atom | Conditional polling with ETag/Last-Modified | Normal polling |
| HTML or JSON page | Cached scraping | Exponential backoff |
| Local file or folder | File watcher | Periodic scan |
| User submission | Immediate ingest | Manual review queue |
| Live stream | Metadata polling and authorized embed | Cached channel record |

The scheduler must respect cache headers, conditional requests, per-source limits, exponential backoff, and network conditions. This is important for cheap hosting, metered links, and field use.

### 4. OPML and portable source lists

Synoptic should support OPML import and export for source portability. This makes it possible to start with an existing feed collection, move between installations, and share curated public source bundles.

OPML is only a transport format. It must not limit Synoptic's richer source model. A Synoptic export should also preserve groups, tags, source type, tracking purpose, and optional connector configuration in a companion JSON file.

### 5. Incremental synchronization

FreshRSS's mobile/offline API model is a good starting point for Synoptic.

Synoptic should define a small synchronization API based on:

- Workspace identifier.
- Cursor or since-token.
- Changed observations.
- Read/unread state.
- Saved items.
- Tags and folders.
- Source health changes.
- Conflict-safe updates.
- Delta pagination.
- Local cache expiration.
- Explicit offline queue replay.

The API should be usable by the web UI, future mobile clients, terminal clients, and field deployments without requiring the full dashboard to load.

### 6. Extensions and connector plugins

FreshRSS's extension model should become a first-class Synoptic connector system.

Each connector should declare:

- Source types it handles.
- Required permissions.
- Network destinations.
- Optional API-key requirements.
- Whether it stores media or only metadata.
- Supported update modes.
- Resource cost.
- Authentication requirements.
- Data transformation fields.
- Health and retry behavior.
- Whether it is safe for offline operation.

Examples:

- RSS/Atom connector.
- WebSub connector.
- HTML/XPath connector.
- JSON/JSON-LD connector.
- Sitemap connector.
- YouTube-compatible public metadata connector.
- Podcast/audio connector.
- Git repository connector.
- PDF/document connector.
- Local folder connector.
- Email or webhook connector.
- User-owned proxy/collector connector.

Paid APIs remain optional. Every core workflow must remain useful using public sources, local files, user-supplied keys, and self-hosted connectors.

### 7. Source health as a product feature

FreshRSS treats source management as an operational concern. Synoptic should go further and make source health visible in every workspace.

Track:

- Last successful collection.
- Last attempted collection.
- HTTP status.
- Authentication state.
- Parser status.
- Items collected.
- Duplicate rate.
- Latency and response size.
- Consecutive failures.
- Current backoff.
- Next scheduled update.
- Push subscription state.
- Content-change detection.
- Whether the source is blocked, offline, moved, or malformed.

A source should be recoverable, editable, testable, pausable, and removable from the dashboard.

### 8. Lightweight deployment patterns

FreshRSS reinforces the Synoptic deployment target:

- One-command Docker Compose deployment.
- SQLite by default.
- No paid service required.
- No external database required for the first installation.
- Optional Postgres for larger installations.
- Automatic migrations.
- Health endpoint.
- Backup and restore commands.
- CLI setup and administration.
- Static frontend assets served by the application.
- Clear file-permission and private-data guidance.
- Operation on a low-cost VPS, home server, Raspberry Pi-class computer, or temporary field server.

Synoptic should keep the dependency footprint small. Heavy search, transcription, embeddings, browser automation, and media processing must be optional workers, not requirements for the baseline installation.

### 9. Efficient reader interactions

FreshRSS is also a reference for high-throughput information handling. Synoptic should include:

- Keyboard shortcuts.
- Fast mark-read and save actions.
- Folder and tag navigation.
- Dense and comfortable reading modes.
- Unread and changed-only views.
- Open-original-source action.
- Compact mobile layout.
- Offline cached reading.
- Focus mode for a single topic or investigation.
- Bulk actions.

These should work in Command Center, Research Desk, and Modular World View, not only in a feed-reader screen.

### 10. Resharing and export

Synoptic should let a user export or share a controlled view without forcing everyone to use Synoptic.

Support:

- RSS and Atom views.
- JSON observation feeds.
- HTML briefings.
- OPML source bundles.
- Markdown research packets.
- PDF reports.
- CSV event tables.
- GeoJSON for non-sensitive public observations.
- Read-only workspace views.
- Webhooks and outbound notifications.

Exports must preserve provenance and timestamps. A generated summary must distinguish source facts, extracted claims, user notes, and model-generated interpretation.

## What we should not copy

### RSS as the core data model

An RSS item is not enough for Synoptic. We need an observation model that can represent:

- Text.
- Images.
- Video.
- Audio.
- Documents.
- Maps and coordinates.
- Entities.
- Claims.
- Events.
- Relationships.
- Revisions.
- Source provenance.
- Collection time versus publication time.
- Confidence and corroboration.
- User notes and analyst judgments.

Feeds should be one connector that produces observations.

### The feed-reader information architecture

Synoptic should not become a list of subscriptions with an article column. The dashboard must remain centered on user goals:

- Follow a topic.
- Research a question.
- Track an incident.
- Monitor a place.
- Compare claims.
- Understand what changed.
- Prepare for travel or field work.
- Build a source-backed briefing.
- Maintain a watchlist.

FreshRSS's folders and tags are useful building blocks, but the main navigation should be workspace- and investigation-oriented.

### The PHP stack

FreshRSS's PHP implementation is appropriate for its project and should not be copied into Synoptic. Synoptic already has a lightweight Python backend and Preact frontend. We should borrow the architecture patterns, data-handling discipline, and deployment expectations while keeping the existing stack.

### Treating publication time as collection time

Synoptic must separately store:

- Original publication time.
- Last modified time.
- First observed time.
- Last observed time.
- First corroborated time.
- Local ingestion time.

This is essential for research, breaking events, delayed publication, and offline synchronization.

### Assuming every source is stable

Web pages change, feeds break, live streams move, APIs disappear, and governments or providers may restrict access. Source definitions must be versioned, health-monitored, and replaceable. Users must be able to see why a source stopped producing data.

## Proposed Synoptic ingestion architecture

```
User intent
  -> discovery candidates
  -> source definition
  -> connector selection
  -> fetch / push / local import
  -> normalization
  -> deduplication
  -> observation and evidence records
  -> topic / incident / workspace routing
  -> alerts, research views, exports
```

The important boundary is between a connector and an observation:

- A connector knows how to obtain material.
- A normalizer turns material into a common record.
- An observation keeps the original source and provenance.
- A workspace decides how the observation is displayed and used.
- Optional analysis creates claims, clusters, summaries, timelines, and relationships.

## Recommended data model additions

### Source

- id
- workspace_id
- name
- canonical_url
- source_type
- connector_id
- fetch_mode
- enabled
- configuration
- credentials_reference
- schedule
- last_success_at
- last_attempt_at
- next_attempt_at
- status
- error_count
- last_error
- etag
- last_modified
- bytes_received
- latency_ms

### SourceGroup

- id
- workspace_id
- name
- description
- color
- ordering

### SourceMembership

- source_id
- group_id
- tags

### Observation

- id
- source_id
- external_id
- canonical_url
- observed_at
- published_at
- modified_at
- title
- summary
- content_reference
- media_references
- language
- entities
- locations
- raw_payload_reference
- content_hash
- provenance

### SyncCursor

- client_id
- workspace_id
- cursor
- last_seen_at
- last_acknowledged_at

## Recommended implementation order

### Phase 1 — FreshRSS-inspired ingestion baseline

- Add source CRUD.
- Add source groups and tags.
- Add RSS/Atom parsing with conditional requests.
- Add OPML import/export.
- Add source health records.
- Add incremental observation API.
- Replace dashboard demo data with persisted source/observation data where the backend already supports it.

### Phase 2 — Broader public-source coverage

- Add WebSub subscriptions.
- Add HTML/XPath extraction.
- Add JSON/JSONPath extraction.
- Add sitemap discovery.
- Add generic webpage change detection.
- Add video and audio metadata connectors.
- Add local file and folder ingestion.

### Phase 3 — User intent and discovery

- Paste URL discovery.
- Search/topic/entity/location discovery.
- Candidate source review.
- Automatic source grouping.
- User-defined schedules and alert rules.
- First-run World Now generated from an explicit source policy.

### Phase 4 — Offline and field operation

- Cursor-based sync.
- Service worker cache policy.
- Low-bandwidth mode selected automatically from resource assessment.
- Offline queue for notes and source changes.
- Exportable briefing bundles.
- Local-only workspace option.
- CLI administration and backup/restore.

### Phase 5 — Connector ecosystem

- Connector manifest.
- Permission and destination review.
- Install/enable/disable/update connector controls.
- Connector test harness.
- Resource budget declarations.
- Signed or locally trusted connector packages.
- Documentation and example connector SDK.

## Immediate repository work

The next implementation batch should be:

1. Create the persistent source model and source-health model.
2. Add source CRUD and test endpoints.
3. Add RSS/Atom ingestion with ETag and Last-Modified support.
4. Add OPML import/export.
5. Add source management to the dashboard.
6. Add incremental observation sync.
7. Add tests for malformed feeds, duplicate items, changed feed URLs, backoff, and offline recovery.
8. Keep the existing Preact UI and adaptive resource assessment.
9. Keep all paid providers optional and isolated behind connector configuration.

## Final decision

Use FreshRSS as a reference for:

- Lightweight self-hosting.
- Feed lifecycle management.
- Scraping fallback.
- Push updates.
- Portable source lists.
- Offline synchronization.
- Extensions.
- CLI operations.
- Efficient reading and source health.

Do not fork FreshRSS, do not make RSS the center of Synoptic, and do not replace the current Python/Preact direction. Synoptic should absorb the best ingestion patterns and expand them into a general-purpose, user-configurable observation and research platform.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

## Sequence status

Any phases, batches, implementation orders, or rollout sequences written in this supporting document are historical or subject-specific source material. The only active implementation sequence is in [ROADMAP.md](ROADMAP.md).

End source copy.


### GODS_EYE_VIEW_INTEGRATION_ROADMAP.md

Original source copy, synchronized from main:

# God’s Eye View Integration Roadmap

## Purpose

This roadmap records the complete architectural assessment of [God’s Eye View](https://github.com/bilawalsidhu/gods-eye-view) and the capabilities Synoptic should adopt from it.

Synoptic must not become a copy of God’s Eye View. God’s Eye View is a spatial-intelligence visualisation product; Synoptic is a deterministic, free-first information aggregation, investigation, verification, and research platform.

The reusable value is the architecture underneath the interface:

```text
registered sources
      ↓
provider adapters
      ↓
normalized observations
      ↓
evidence, claims, entities, locations, and timelines
      ↓
typed tools
      ↓
research workflows and runs
      ↓
reports, maps, MCP, voice, and optional constrained-model assistance
```

The core path must remain useful without model inference.

## Baseline decision

Adopt these God’s Eye View patterns:

- declarative source/provider manifests;
- normalized source snapshots;
- explicit freshness, coverage, partial, fallback, and unavailable states;
- typed query/action tools;
- one canonical tool catalog with surface projections;
- workflow registry and run lifecycle;
- immutable renderer-neutral artifacts;
- explicit geospatial scopes, geometry, buffers, and routing;
- transport-neutral voice sessions;
- MCP as a catalog adapter;
- provider budgets, timeouts, caching, and typed failures;
- source/license/attribution governance;
- layered deterministic testing and CI.

Do not import these wholesale:

- the Cesium/3D globe stack;
- God’s Eye View’s visual identity or product framing;
- bundled datasets without individual licence review;
- mandatory cloud realtime voice;
- unauthenticated remote/local MCP assumptions;
- provider-specific business logic;
- renderer-specific objects in the research core.

## Required Synoptic architecture

### 1. Source and provider registry

Create a registered source manifest and adapter layer under `app/sources/`.

Each source must declare:

- stable source ID;
- provider and endpoint;
- modality and format;
- language and geographic coverage;
- authentication requirements;
- collection method;
- timeout, byte, item, and concurrency limits;
- freshness and stale-data policy;
- retry and fallback policy;
- caching and retention rules;
- licence, attribution, and redistribution terms;
- privacy and sensitivity classification;
- kill switch;
- review date.

The browser or user must select a registered source ID, never an arbitrary upstream URL.

Recommended modules:

```text
app/sources/
  registry.py
  manifests.py
  contracts.py
  adapters/
  health.py
  licensing.py
  policies.py
```

### 2. Normalized source snapshots

Every connector must return the same envelope:

```json
{
  "source_id": "source-id",
  "retrieved_at": "...",
  "observed_at": "...",
  "status": "nominal|partial|degraded|stale|fallback|unavailable",
  "freshness": "current|stale|unknown",
  "coverage": {},
  "items_received": 0,
  "items_accepted": 0,
  "items_rejected": 0,
  "fallback": false,
  "retry_at": null,
  "errors": [],
  "provenance_id": "..."
}
```

The same snapshot must drive:

- source-health UI;
- search;
- reports;
- voice responses;
- MCP;
- diagnostics;
- model evidence packets.

Provider observation time must remain separate from local retrieval time.

### 3. Observation, evidence, and provenance model

Expand Synoptic beyond the current workspace/source/item foundation.

Add first-class records for:

- raw observations;
- item versions;
- evidence fragments;
- source lineage;
- claims;
- claim support;
- contradictions;
- entities and aliases;
- locations and location mentions;
- relationships;
- timeline events;
- research projects;
- research questions;
- hypotheses;
- annotations;
- reports;
- report sections;
- tool runs;
- workflow runs;
- geospatial observations;
- voice sessions.

Every derived result must link to:

- source and URL/local reference;
- content hash and version;
- publication and retrieval times;
- exact paragraph/page/slide/timestamp/image region/API record;
- transformation history;
- extraction method;
- confidence;
- verification state;
- supporting evidence;
- contradictory evidence;
- whether it is observed, deterministically extracted, model-generated, user-entered, or unresolved.

### 4. Canonical typed tool catalog

Create a single catalog under `app/tools/`.

Tool definitions must include:

- stable name;
- query or action kind;
- description;
- closed input schema;
- required services;
- permission requirements;
- confirmation requirements;
- structured result schema;
- stable error taxonomy;
- cancellation support.

Initial tools:

- `search_sources`;
- `list_sources`;
- `get_source_health`;
- `collect_source`;
- `search_items`;
- `search_entities`;
- `search_locations`;
- `get_evidence`;
- `compare_sources`;
- `compare_claims`;
- `build_timeline`;
- `find_contradictions`;
- `extract_locations`;
- `route_between_points`;
- `calculate_reachability`;
- `trace_provenance`;
- `create_research_run`;
- `get_run_status`;
- `export_report`.

Use typed errors:

```text
invalid_arguments
unauthorized
unavailable
unsupported
malformed
rate_limited
retry_later
stale_data
insufficient_evidence
```

Tools must be dependency-injected and must not contain UI, voice, MCP, or provider-specific presentation logic.

### 5. Tool surfaces

The canonical catalog must project into separate surfaces:

- internal workflow tools;
- REST/API tools;
- voice tools;
- MCP tools;
- CLI tools;
- admin/test tools.

Surface filtering is not authorization. Authorization, workspace scoping, audit logging, rate limiting, and policy enforcement must happen at the catalog boundary and again in the executor.

### 6. Workflow and run manager

Implement the separation:

```text
tool       = one operation
workflow   = product-level research procedure
run        = one execution with lifecycle and provenance
artifact   = serializable presentation output
```

Run states:

```text
queued → running → succeeded
                  ↘ failed
                  ↘ cancelled
```

Each run must preserve:

- immutable input;
- workspace and user;
- origin: UI, API, CLI, voice, MCP, or scheduled job;
- tool calls and parameters;
- source successes and failures;
- retries and fallbacks;
- evidence IDs;
- claims and contradictions;
- geospatial artifacts;
- output and report IDs;
- timestamps;
- cancellation reason;
- reproducibility metadata.

Required guarantees:

- idempotency keys;
- cancellation and abort propagation;
- timeout;
- stale-run protection;
- retry policy;
- progress events;
- audit events;
- renderer-independent artifacts;
- no silent loss of failed sources.

### 7. Geospatial translation and spatial analysis

Location must be a first-class analytical layer, not just a map decoration.

Required pipeline:

```text
unstructured text/media/data
      ↓
location mention extraction
      ↓
geocoding and disambiguation
      ↓
coordinate/geometry confidence
      ↓
time validity and source evidence
      ↓
buffers and affected areas
      ↓
routing and reachability
      ↓
map/report artifact
```

Implement:

- place-name extraction;
- entity/place disambiguation;
- point, line, polygon, corridor, and affected-area geometry;
- administrative hierarchy;
- coordinate confidence;
- alternative candidates;
- source-backed verification;
- temporal validity;
- antimeridian-safe bounds;
- buffer generation;
- route calculation;
- reachable-node analysis;
- nearby hospitals, shelters, water, roads, ports, airports, and infrastructure;
- conflicting location evidence;
- explicit unavailable/estimated states.

Use OSRM, Valhalla, or another open routing graph behind a provider interface. Routing must never convert an unverified location into a falsely precise answer.

Recommended modules:

```text
app/geospatial/
  entities.py
  geocoding.py
  geometry.py
  routing.py
  reachability.py
  provenance.py
```

Every spatial result must contain requested area, actual coverage, resolution, source coverage, confidence, and freshness.

### 8. Voice command and spoken research mode

Voice must be an interface to the same deterministic command and tool layer, never a separate assistant implementation.

Implement a transport-neutral session kernel:

- start;
- stop;
- cancel;
- transcript;
- parse;
- dispatch;
- confirmation;
- progress;
- result;
- error;
- completion.

Default mode:

- push-to-talk;
- visible microphone state;
- visible transcript;
- no always-on listener;
- deterministic command grammar;
- explicit cancellation;
- confirmation for sensitive actions.

Speech recognition is an optional boundary because speech-to-text itself requires a model or service. Supported adapters may include:

- browser/system recognition;
- local `whisper.cpp`;
- optional configured remote provider;
- typed-input fallback.

Voice must work without an LLM after transcription. Commands pass through deterministic matching, validation, and canonical tools.

Sensitive actions require explicit confirmation:

- deletion;
- publication;
- external transmission;
- credential changes;
- private-data sharing;
- paid provider calls;
- source activation with privacy implications.

Original audio is discarded by default. If recording is enabled, retention and deletion must be explicit.

Required voice audit data:

- transcript;
- language;
- recognition provider;
- confidence where available;
- interpreted command;
- confirmation;
- execution result;
- evidence and citations;
- audio retention state.

### 9. Constrained-model boundary

The core platform must work with model inference disabled.

When enabled, a small model may receive only a bounded evidence packet containing:

- user question;
- selected evidence;
- source metadata;
- calculated values;
- known conflicts;
- allowed output schema.

Allowed tasks:

- structured extraction;
- evidence classification;
- claim grouping;
- contradiction explanation;
- cited synthesis;
- unanswered-question identification.

The model must return:

- supporting evidence IDs;
- contradictory evidence IDs;
- uncertainty;
- inference status;
- unanswered questions.

It must not browse unrestricted data, invent sources, execute arbitrary tools, silently remove contradictions, or replace original evidence.

### 10. MCP and API interoperability

Implement MCP in two layers:

```text
portable protocol adapter
      ↓
Synoptic catalog

deployment adapter
      ↓
services, authentication, workspace policy, audit, transport
```

Expose the same canonical tools through:

- REST;
- MCP stdio;
- authenticated MCP HTTP;
- CLI;
- WebSocket/SSE progress events;
- Python client;
- scheduled jobs;
- webhooks.

Remote MCP must require real authentication and workspace authorization. A panel key or local URL is not sufficient access control.

### 11. Security and privacy

Adopt:

- fixed provider registry;
- no arbitrary upstream URLs;
- SSRF protection;
- redirect host validation;
- MIME, byte, timeout, and response-count limits;
- provider-specific budgets;
- server-only secret storage;
- authenticated APIs;
- workspace authorization;
- explicit confirmation;
- audit logs;
- privacy notices;
- external-media consent;
- source-specific data-sharing disclosure;
- secret redaction;
- network-denial tests;
- source kill switches.

Do not rely on same-site checks as authentication. Do not treat process-local rate limits as billing protection. Do not use a development server as a production security boundary.

### 12. Licensing and source governance

Add a machine-readable source/license ledger enforced by CI.

Required fields:

- provider;
- endpoint;
- licence and terms URL;
- attribution;
- redistribution permission;
- derived-data restrictions;
- caching limits;
- credentials;
- commercial/geographic restrictions;
- privacy restrictions;
- kill switch;
- review date.

Code licence, bundled-data licence, runtime-provider terms, media permissions, and user-imported material must remain separate.

### 13. Resource adaptation

Implement device- and workload-aware policy for:

- source polling;
- extraction;
- geocoding;
- routing;
- indexing;
- report generation;
- map rendering;
- optional model calls.

Use:

- lazy loading;
- bounded queues;
- concurrency limits;
- request coalescing;
- byte limits;
- exponential backoff;
- provider cooldowns;
- cache budgets;
- stale-on-error only where permitted;
- hysteresis around expensive resources;
- warm/cold performance measurements;
- source-specific freshness windows.

Do not import God’s Eye View’s heavy Cesium stack. Synoptic should use a lightweight 2D map first and keep geospatial processing independent of rendering.

### 14. Testing and CI

Create separate gates for:

1. pure contract/unit tests;
2. deterministic integration tests;
3. provider fixture tests;
4. security-negative tests;
5. geospatial tests;
6. voice tests using fake speech adapters;
7. frontend/browser tests;
8. optional model-routing tests;
9. deployment and backup tests;
10. licensing and source-policy checks.

Model tests should assert tool selection, argument validity, bounded output, evidence IDs, and refusal behavior—not exact prose.

## Implementation order

### Batch 0 — Baseline reconciliation

- inspect the live Synoptic branch;
- fix current source/item parsing defects;
- add regression coverage;
- document the current schema and API;
- add content hashes, provenance IDs, freshness, and typed source errors;
- verify backend and dashboard together.

### Batch 1 — Source contracts and observations

- source registry;
- manifests;
- connector interface;
- raw observation storage;
- normalized snapshots;
- source health;
- licensing ledger;
- provider limits and retries.

### Batch 2 — Evidence and research model

- evidence fragments;
- item versions;
- claims;
- entities;
- locations;
- timelines;
- contradictions;
- research projects/questions;
- report provenance.

### Batch 3 — Canonical tools

- tool catalog;
- schemas;
- results;
- errors;
- interceptors;
- authorization;
- workspace scoping;
- query tools;
- source/tool audit events.

### Batch 4 — Workflows and runs

- workflow registry;
- run lifecycle;
- cancellation;
- idempotency;
- progress;
- source failure preservation;
- artifacts;
- report generation.

### Batch 5 — Spatial analysis

- geocoding;
- disambiguation;
- geometry;
- buffers;
- OSRM/Valhalla adapter;
- reachability;
- route evidence;
- map artifacts.

### Batch 6 — Voice

- session kernel;
- push-to-talk;
- deterministic grammar;
- speech adapter interface;
- command confirmation;
- cancellation;
- transcript and audit records;
- optional TTS.

### Batch 7 — Constrained model

- bounded evidence packet;
- model adapter;
- schema validation;
- citations;
- conflict preservation;
- model-disabled acceptance tests.

### Batch 8 — MCP, API, and workspace UI

- REST/tool endpoints;
- MCP stdio/HTTP;
- authenticated remote access;
- research desk;
- source-health view;
- evidence/claim/contradiction views;
- timeline and map views;
- voice controls;
- report export.

### Batch 9 — Hardening and release

- security gates;
- licensing gates;
- dependency/secret/container scanning;
- backup/restore drills;
- resource benchmarks;
- accessibility;
- deployment qualification;
- documentation;
- migration and rollback verification.

## Completion criteria

This integration is complete when Synoptic can:

- collect multiple independent sources;
- preserve successful and failed source attempts;
- normalize all observations into a common model;
- trace every claim to exact evidence;
- represent entities, locations, time, and contradictions;
- geocode and route with explicit uncertainty;
- execute research workflows without a model;
- expose the same tools through UI, API, MCP, CLI, and voice;
- use voice with optional speech services and no mandatory LLM;
- give a small model only bounded evidence packets;
- retain source freshness, coverage, fallback, and licensing state;
- run on local hardware with bounded resources;
- operate without paid providers or external AI;
- export a defensible, cited research package;
- pass deterministic, security, provider, geospatial, voice, and deployment tests.


## AlternativeTo six-product expansion

The audit of the exact [God’s Eye View AlternativeTo page](https://alternativeto.net/software/gods-eye-view/) identified six alternatives:

1. World Monitor
2. World Wide View
3. World Monitor GDELT
4. War Monitor
5. World News Pulse
6. Mappit

AlternativeTo is a discovery source, not an authoritative technical source. Product identity, implementation, licensing, and data rights must be verified independently before adoption.

### Comparative decision

| Product | Primary contribution | Model dependence | Synoptic priority |
|---|---|---:|---:|
| World Monitor | Multi-domain source aggregation, APIs, MCP, caching, alerts | Mixed | Critical |
| World Wide View | Plugin-driven geospatial platform and event bus | Low/unclear for core | Very high |
| World Monitor GDELT | GDELT/media-signal mapping | High/unclear | Medium |
| War Monitor | Verification, source families, conflict threads, reconciliation | High | Very high |
| World News Pulse | Lightweight GDELT map, tone, rankings, snapshots | Limited/unclear | Medium |
| Mappit | Place-time corpus, storylines, replay, map layers, MCP | High | Very high |

### World Monitor requirements

Study and implement:

- one canonical service layer behind frontend, REST, MCP, CLI, SDK, voice, and scheduled jobs;
- source-specific manifests, freshness, attribution, fallbacks, and provider limits;
- independent provider loading so one failed source does not suppress the rest;
- cached normalized snapshots;
- source-health and entitlement states;
- cross-domain layers for conflict, aviation, maritime, markets, cyber, disasters, energy, infrastructure, health, and humanitarian data;
- authenticated MCP execution with optional public capability discovery;
- source-aware alerts, cooldowns, delivery records, and webhook verification;
- separate raw observations, deterministic aggregates, derived scores, and model-generated analysis;
- generated or shared API contracts to prevent UI/API schema drift.

Do not copy AGPL-3.0 code or external provider data without a deliberate licence and data-terms review.

### World Wide View requirements

Study and implement:

- source/plugin manifests;
- declared capabilities and permissions;
- a typed internal event bus;
- REST for historical research and SSE/WebSocket for live updates;
- lazy activation of expensive layers;
- renderer-neutral GeoJSON and entity artifacts;
- plugin/source separation from the map renderer;
- controlled Agent Bus commands for focusing maps, evidence, timelines, and layers.

Synoptic plugins must run in controlled workers or isolated processes, use registered host allowlists, declare permissions, expose licence/retention metadata, be revocable, and have resource limits. Do not execute untrusted plugins in the main browser context. Do not copy the Elastic-2.0 core without licence analysis.

### World Monitor GDELT requirements

Treat this as a separate and technically ambiguous product identity, not as the canonical open-source World Monitor repository.

Use the underlying GDELT concept as a registered media-signal provider:

```text
GDELT record
  → media observation
  → location candidate
  → time-window aggregation
  → source-family analysis
  → event hypothesis
```

Every GDELT-derived record must preserve:

- article count;
- distinct publishers;
- source-family count;
- language;
- time window;
- geographic role and precision;
- grid resolution;
- tone and theme;
- media-volume bias;
- verification state;
- original source links.

A media signal must never be treated as a confirmed event without independent evidence.

### War Monitor requirements

Implement the deterministic parts of the documented conflict pipeline:

- event records separate from source articles;
- RSS, Telegram, OSINT, and other connector outputs;
- hashing and exact/fuzzy deduplication;
- source-family grouping;
- event taxonomy;
- location and actor extraction;
- corroboration;
- verification states;
- conflict/research threads;
- reconciliation passes;
- event correction and withdrawal;
- severity components;
- source-linked timelines;
- configurable threshold alerts.

Verification state machine:

```text
unverified
  → single-source
  → corroborated
  → confirmed

confirmed
  → disputed
  → downgraded
  → withdrawn
```

Every transition must preserve the previous state, new state, evidence IDs, source-family count, rule version, timestamp, and automatic/human origin.

Do not use model-generated classification, geolocation, severity, threading, or confirmation as the deterministic authority.

### World News Pulse requirements

Implement a lightweight GDELT media-signal surface:

- scheduled 15-minute or source-configured snapshots;
- headline search;
- deterministic theme filters;
- country and location grouping;
- tone and intensity visualizations;
- reproducible high-impact and unexpected rankings;
- direct original-source links;
- saved query parameters;
- historical snapshots.

Every ranking must expose its formula version, input window, source count, source diversity, and bias caveat. Tone, volume, or “impact” must not be presented as factual event severity.

### Mappit requirements

Adopt the place-and-time research model:

```text
place + time + storyline + evidence
```

Implement:

- durable place records;
- versioned observations and daily snapshots;
- storylines and event threads;
- independent-source counts;
- publisher identity and source-family relationships;
- source-link validation;
- location roles;
- historical map replay;
- typed map layers;
- user pins and collections;
- private/public visibility;
- collaborative comments and moderation;
- route and directions artifacts;
- read-only MCP tools.

A location must preserve its role:

```text
event_location
mentioned_location
actor_location
source_location
route_location
affected_area
```

Mappit.ai’s AI classification, geolocation, clustering, analysis, and assistant features remain optional inspirations, not core requirements. Do not conflate Mappit.ai with the older mappit.net participatory-mapping service.

## New Synoptic data model additions

Add first-class records for:

- `source_families`;
- `publisher_relationships`;
- `observation_versions`;
- `event_records`;
- `event_evidence`;
- `event_links`;
- `verification_transitions`;
- `severity_components`;
- `research_threads`;
- `thread_events`;
- `alert_rules`;
- `alert_instances`;
- `alert_deliveries`;
- `media_signals`;
- `map_layers`;
- `map_artifacts`;
- `map_annotations`;
- `forecast_records`;
- `forecast_probability_history`;
- `forecast_resolutions`;
- `forecast_scores`.

Every event, claim, location, alert, map layer, and forecast must link to source lineage and evidence.

## New deterministic alert lifecycle

```text
candidate
  → active
  → updated
  → stale
  → resolved
  → expired
  → withdrawn
```

Alert rules must support:

- geography and geofences;
- event type;
- source and source family;
- freshness;
- verification state;
- confidence;
- severity components;
- independent-source count;
- escalation delta;
- cooldown;
- acknowledgement;
- delivery history;
- source failure conditions.

## New historical replay requirement

Synoptic must never represent only the current state. It must preserve what was known at each point in time:

- observations available at that time;
- source health at that time;
- verification state at that time;
- evidence supporting the state;
- later corrections and downgrades;
- reports generated from the historical state.

## New plugin and extension security requirements

Any source/plugin extension must declare:

- plugin ID and version;
- publisher;
- permissions;
- registered network hosts;
- licence;
- data retention;
- resource limits;
- signature or explicit trust state;
- sandbox mode;
- revocation state.

Extensions must not receive arbitrary shell, SQL, filesystem, credential, or network access.

## Optional forecasting phase

Forecasting is not part of Synoptic’s inference-free core. After the evidence platform is mature, add an isolated forecasting ledger with:

- explicit forecast questions;
- resolvability criteria;
- probability history;
- evidence snapshots;
- assumptions and counterevidence;
- forecast horizon;
- methodology version;
- resolution;
- Brier score;
- calibration history;
- source/domain reliability.

Observed facts, deterministic indicators, hypotheses, model interpretations, and forecasts must remain separate object types.

## Revised implementation order

1. Baseline reconciliation and current defect fixes.
2. Source registry, manifests, provider limits, licensing, and health.
3. Versioned observations, evidence, publishers, and source families.
4. Deterministic events, deduplication, verification, threads, and reconciliation.
5. Geospatial provenance, location roles, geometry, geofences, and routing.
6. Deterministic alert rules, lifecycle, delivery, and audit.
7. Canonical REST/MCP/CLI/voice tool surfaces.
8. Place-time research UI, historical replay, map artifacts, and collaboration.
9. Optional bounded model adapter.
10. Optional forecast ledger and calibration.
11. Security, licensing, resource, accessibility, backup, and release qualification.

## Final design rule

Synoptic must remain useful with zero inference:

- ingestion;
- aggregation;
- search;
- deduplication;
- source comparison;
- evidence inspection;
- event verification;
- timelines;
- maps;
- routing;
- alerts;
- reports;
- MCP;
- voice commands.

Models may enrich, translate, summarize, propose clusters, or generate optional forecasts, but they must never be the foundation, authority, security boundary, or source of truth.


## Forecasting is a first-class Synoptic subsystem

Forecasting is not merely an optional future add-on. Synoptic must be able to estimate the likelihood of future incidents, conflicts, disruptions, hazards, and other user-defined outcomes from historical and live evidence.

The core distinction is:

~~~text
observed facts
      ↓
deterministic indicators
      ↓
forecast features
      ↓
forecast model or rule
      ↓
probability with horizon
      ↓
later outcome resolution
      ↓
calibration and scoring
~~~

Synoptic must never present a forecast as a fact, prediction certainty, or operational guarantee.

### Forecast types

Support forecasts for:

- incident occurrence;
- conflict escalation;
- conflict spread;
- infrastructure failure;
- route or access disruption;
- humanitarian deterioration;
- protest or unrest activity;
- cyber incident recurrence;
- disaster impact;
- supply or transport disruption;
- source or signal anomalies;
- user-defined measurable outcomes.

Each forecast must define:

- a precise question;
- geographic scope;
- event/outcome definition;
- forecast horizon;
- probability;
- baseline;
- evidence snapshot;
- indicators used;
- assumptions;
- counterevidence;
- uncertainty;
- methodology version;
- publication time;
- resolution criteria;
- resolution time;
- outcome;
- calibration score.

Example:

~~~json
{
  "question": "Will a road closure be reported within this corridor during the next 72 hours?",
  "scope": {
    "geometry": {},
    "location_id": "loc-123"
  },
  "horizon": {
    "start": "...",
    "end": "..."
  },
  "probability": 0.63,
  "baseline_probability": 0.18,
  "evidence_ids": ["ev-1", "ev-2"],
  "indicators": [
    "increasing incident velocity",
    "weather deterioration",
    "two independent disruption reports"
  ],
  "counterevidence": [],
  "methodology": "deterministic-risk-v1",
  "status": "open"
}
~~~

### Deterministic forecasting core

The inference-free forecasting path must use explainable features such as:

- historical event frequency;
- recurrence intervals;
- event velocity;
- escalation or de-escalation trend;
- geographic spread;
- proximity to infrastructure;
- source-family diversity;
- corroboration;
- freshness;
- seasonality;
- change points;
- persistence;
- missing-data penalties;
- related historical episodes;
- known leading indicators;
- baseline rates.

The deterministic engine may use:

- moving averages;
- exponentially weighted rates;
- survival/hazard estimates;
- Bayesian updating with explicit priors;
- change-point detection;
- logistic or count models;
- state-transition models;
- calibrated rule scores;
- historical analogues.

Every forecast must expose which method produced it and how each indicator affected the result.

### Optional model-assisted forecasting

A small model may propose:

- additional indicators;
- alternative hypotheses;
- event relationships;
- candidate forecasts;
- counterarguments;
- narrative explanations.

It may not silently publish a forecast. Model-assisted forecasts must pass deterministic validation and be stored with:

- model/provider;
- model version;
- prompt or input-packet version;
- evidence IDs;
- output schema;
- uncertainty;
- validation result;
- human approval state where required.

### Forecast updates

Forecasts must be versioned rather than overwritten:

~~~text
0.31 → 0.44 → 0.67 → 0.52 → resolved
~~~

Every update records:

- previous probability;
- new probability;
- delta;
- new evidence;
- changed assumptions;
- source failures;
- update reason;
- timestamp;
- responsible workflow;
- model or rule version.

### Forecast resolution and scoring

A forecast cannot be evaluated until its outcome definition is resolved.

For binary outcomes, Synoptic should calculate the Brier score:

~~~text
Brier score = (probability - outcome)^2
~~~

The system should provide:

- calibration curves;
- reliability diagrams;
- Brier scores;
- resolution and sharpness;
- performance by domain;
- performance by geographic region;
- performance by forecast horizon;
- performance by source set;
- performance by methodology version;
- comparison of deterministic and model-assisted methods.

Accuracy must not be evaluated only by whether an event happened. A forecast that assigns 0.51 to everything is different from a calibrated forecast that distinguishes high and low risk.

### Forecast safety and presentation

The UI must clearly separate:

- observed evidence;
- deterministic indicators;
- hypotheses;
- forecast probability;
- model interpretation;
- resolved outcome.

Every forecast view must show:

- probability;
- horizon;
- scope;
- confidence/uncertainty;
- baseline;
- evidence;
- counterevidence;
- method;
- last update;
- missing data;
- resolution status;
- calibration history where available.

Use language such as:

- “estimated likelihood”;
- “based on available evidence”;
- “uncertainty is high because…”;
- “not a confirmed event”;
- “data coverage is incomplete”.

Do not use:

- “will happen”;
- “guaranteed”;
- “confirmed future event”;
- a single unexplained risk number.

### Forecasting roadmap placement

Forecasting becomes a core vertical after the evidence/event foundation:

1. versioned observations and provenance;
2. event/evidence/entity/location model;
3. source independence and verification;
4. deterministic indicators and alerting;
5. forecast objects, horizons, updates, and resolution;
6. historical backtesting and calibration;
7. optional model-assisted forecasts;
8. forecasting dashboards, reports, and MCP tools.

Forecasting must remain separate from operational decision authority. Synoptic provides evidence-backed estimates and transparent uncertainty; users remain responsible for decisions.


## Complete capability-inventory expansion

The shared capability assessment establishes that Synoptic is not merely a monitoring, conflict, map, or forecasting application. It is a local-first, free-first, general-purpose information, research, field-coordination, incident, and evidence system.

Its five workflow modes are first-class:

| Mode | Purpose |
|---|---|
| Follow | Continuous monitoring, rules, alerts, snapshots, and explainability |
| Research | Questions, hypotheses, claims, evidence, comparisons, and cited reports |
| Incident | Chronology, status history, conflicting accounts, and situation reports |
| Field | Offline assignments, check-ins, voice, low bandwidth, and queued synchronisation |
| Idea | Concepts, assumptions, arguments, revision tracking, and conversion into research or follows |

All modes share the same workspaces, sources, observations, evidence, entities, locations, timelines, claims, tasks, alerts, reports, and provenance.

### Complete source coverage

The source architecture must support:

- RSS, Atom, websites, sitemaps, JSON, CAP, tables, and public APIs;
- video, audio, captions, transcripts, keyframes, OCR, and timestamped evidence;
- PDFs, Office files, archives, spreadsheets, and fine-grained document locators;
- images, OCR regions, metadata, and image provenance;
- GitHub, GitLab, Gitea, Forgejo, commits, issues, and repositories;
- social and federated sources;
- scientific, government, health, hazard, humanitarian, and open-data sources;
- webhooks and live streams;
- local files, notes, and imported workspace material.

Automatic source discovery must parse the user’s intent, search registries/catalogues, rank sources by relevance, diversity, health, cost, licence, and coverage, and propose a source set before collection.

### Complete shared data model

The roadmap must include these core records:

~~~text
Source
Connector
FetchJob
RawObservation
ObservationVersion
NormalisedItem
EvidenceFragment
Publisher
SourceFamily
Entity
Location
Event
Claim
Hypothesis
Relationship
TimelineEvent
ResearchProject
ResearchQuestion
Incident
FieldAssignment
Idea
Forecast
Alert
Task
Report
MapLayer
MapArtifact
AuditEvent
~~~

Every result must preserve:

- original source and URL/local reference;
- exact page, paragraph, character, byte, sheet, row, timestamp, frame, or image-region locator;
- publication, observation, and collection timestamps;
- content hash and version;
- source-family and syndication lineage;
- extraction and transformation history;
- geographic interpretation;
- evidence status;
- contradictions;
- model/provider metadata;
- user annotations;
- corrections and supersession.

### Evidence and provenance risk

The evidence-locator and provenance system is a top-level architecture risk. It must be implemented before reports, forecasts, maps, and model features are built.

No report, alert, map, forecast, or conclusion may exist without a traceable path back to the exact observations used to create it.

### Multi-domain research

Synoptic must combine, where enabled:

- news and public reporting;
- conflict and protest signals;
- cyber and technical intelligence;
- infrastructure;
- aviation and maritime;
- weather and disasters;
- health and disease;
- humanitarian displacement;
- energy and markets;
- transport and logistics;
- public records;
- field submissions;
- repositories and technical sources.

Each domain publishes into the same normalized observation, evidence, event, and provenance model. Independent sources must be collected independently; source success, staleness, partial coverage, and failure must all be preserved.

## Operational and humanitarian capability

Synoptic must support public-interest situational awareness without becoming a tactical targeting, weapons, intrusion, or covert surveillance system.

### Field mode

Field mode requires:

- offline assignments;
- durable local queues;
- resumable and conflict-aware synchronisation;
- check-ins;
- low-bandwidth updates;
- multilingual and high-contrast interfaces;
- voice entry;
- local evidence capture;
- image/audio/document attachments;
- location and time metadata;
- read-only emergency mode;
- honest capability degradation.

### Humanitarian and disaster coordination

Add:

- affected-population records;
- evacuation flows;
- shelter and site profiles;
- resource and relief inventories;
- service monitoring;
- distribution tracking;
- field validation;
- partner coordination;
- disaster and hazard layers;
- route/access disruption;
- humanitarian situation reports;
- change alerts;
- offline field packs.

Synoptic should learn from systems such as Zite Manager, OCHA coordination dashboards, Qlik relief views, IFRC situational-awareness work, and emergency-management platforms, while remaining general-purpose and inspectable.

### Secure tip-line mode

Secure submissions must be an isolated service boundary supporting:

- anonymous, confidential, and identified submission modes;
- encryption;
- minimal metadata;
- separate reviewer access;
- submission integrity;
- retention and deletion policies;
- isolated storage;
- multilingual intake;
- controlled evidence transfer into a research workspace;
- explicit identity separation;
- audit without exposing whistleblower identity.

Tip-line data must not be treated as an ordinary public source or exposed through normal workspace search without authorization.

## Interoperability and competitive lessons

### Local OSINT investigation

Study Azimut-style capabilities:

- folder-based cases;
- timelines;
- graph views;
- SHA-256 media integrity;
- geolocation proof;
- report export;
- local/manual investigation.

Synoptic must add automatic monitoring, multi-source collection, Follow, Incident, Field, Idea, and Forecast modes.

### Deterministic change monitoring

Study UnlimitedPipe-style capabilities:

- composable source pipelines;
- field-level change detection;
- local execution;
- machine-readable output;
- event-level provenance;
- no-account operation.

Expose these capabilities through Synoptic’s CLI, API, and workflow engine.

### Intelligence analysis

Study Kaseware-style capabilities:

- case management;
- link analysis;
- geospatial search;
- evidence management;
- on-premises and air-gapped deployment.

Synoptic must remain free-first, general-purpose, and user-controlled.

### Threat intelligence

Support interoperability with MISP and OpenCTI where useful:

- structured indicators;
- observables;
- STIX/TAXII-compatible exchange where appropriate;
- confidence;
- marking definitions;
- source references;
- relationships;
- sharing restrictions.

Threat intelligence remains one domain inside Synoptic, not the entire product identity.

### Whistleblowing

Study GlobaLeaks-style boundaries for anonymous submissions, encryption, multilingual intake, reviewer separation, and retention control.

### Common operational picture patterns

Study high-level defensive patterns from TAK, NATO OMNI, MAINSAIL/SINBAD, Fortion-style intelligence systems, and emergency-response networks:

- shared map state;
- multi-source fusion;
- secure collaboration;
- identity and permission boundaries;
- edge/offline operation;
- resilient synchronization;
- source freshness;
- common operational picture concepts.

Explicit exclusions:

- weapons targeting;
- tactical engagement;
- offensive military workflows;
- intrusion operations;
- covert surveillance;
- autonomous operational decisions.

## Revised platform architecture

~~~text
registered sources
      ↓
source discovery and policy
      ↓
raw observations
      ↓
versioned evidence
      ↓
entities, locations, events, and relationships
      ↓
source-family grouping and verification
      ↓
shared workflow layer
      ├─ Follow
      ├─ Research
      ├─ Incident
      ├─ Field
      ├─ Idea
      └─ Forecast
      ↓
maps, alerts, reports, API, MCP, CLI, voice, and offline clients
      ↓
optional bounded model assistance
~~~

The model remains downstream of evidence. It cannot be the source of truth, security boundary, authority for verification, or requirement for basic operation.

## Three critical engineering risks

### 1. Provenance complexity

Every observation, claim, map, alert, forecast, and report must be traceable to exact source material.

### 2. Free-first guarantee

The platform must be continuously tested with:

- paid providers disabled;
- remote models disabled;
- major sources unavailable;
- slow or intermittent networks;
- offline mode;
- local files only;
- limited memory and CPU.

### 3. Interaction integrity

Every visible control, dashboard panel, voice command, alert, and workflow action must connect to a real service and expose honest:

- empty;
- loading;
- stale;
- partial;
- failed;
- unavailable;
- degraded;
- successful

states.

The product must not use attractive mock controls to hide incomplete functionality.

## Revised implementation order

1. Provenance and evidence locators.
2. Source registry, discovery, connector contracts, licensing, health, and resilient ingestion.
3. Versioned observations, publishers, source families, and raw payload storage.
4. Entities, locations, events, claims, relationships, and timelines.
5. Deduplication, source independence, verification, contradictions, and reconciliation.
6. Follow, Research, Incident, Field, and Idea workflow foundations.
7. Geospatial layers, route awareness, geofences, and historical replay.
8. Deterministic alerts, automation, and delivery audit.
9. Offline/field synchronization and low-bandwidth operation.
10. Secure tip-line isolation and controlled evidence transfer.
11. Interoperability with MISP/OpenCTI and public-interest data systems.
12. Forecast objects, deterministic indicators, backtesting, and calibration.
13. REST, MCP, CLI, voice, collaboration, and deployment profiles.
14. Optional constrained model layer.
15. Security, licensing, accessibility, backup, recovery, resource, and release qualification.

## Completion definition for the expanded platform

Synoptic is complete when a user can:

- define any subject, location, incident, question, idea, or forecast;
- discover and combine diverse global sources;
- collect text, media, documents, APIs, repositories, field submissions, and live streams;
- inspect the exact evidence behind every result;
- distinguish independent corroboration from syndicated repetition;
- track entities, locations, events, claims, contradictions, and timelines;
- monitor a subject continuously;
- conduct a structured research project;
- manage an incident;
- operate in the field while offline;
- coordinate humanitarian information and resources;
- submit or receive protected tips;
- create geospatial views and route-aware analysis;
- issue deterministic alerts;
- generate and calibrate forecasts;
- work through REST, CLI, MCP, voice, and the web interface;
- export and restore the complete workspace;
- operate without paid providers, hosted control planes, or remote models.

Synoptic must remain a public-interest research and coordination platform, not a tactical targeting system, not an intrusion framework, not a black-box AI engine, and not a safety guarantee.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

## Sequence status

Any phases, batches, implementation orders, or rollout sequences written in this supporting document are historical or subject-specific source material. The only active implementation sequence is in [ROADMAP.md](ROADMAP.md).

End source copy.


### HUMANITARIAN_MOVEMENT_SAFETY.md

Original source copy, synchronized from main:

# Humanitarian Movement Safety

Synoptic should support humanitarian teams, aid organisations, journalists, medical workers, and civilian convoy operators travelling through unstable, disaster-affected, or conflict-affected areas.

The purpose is to help people understand changing conditions and make safer movement decisions from public, authorised, and user-provided information.

It is not a guarantee of safety and it is not a tactical combat system.

## 1. Movement profile

A user should be able to create a movement plan containing:

- origin;
- destination;
- planned route;
- alternate destinations;
- vehicle type;
- convoy size;
- departure time;
- expected arrival time;
- cargo category;
- medical or humanitarian mission;
- operating constraints;
- communication capabilities;
- fuel range;
- medical capability;
- accessibility requirements;
- permitted roads or crossings;
- areas to avoid;
- emergency contacts;
- team members;
- check-in schedule.

Sensitive details should remain private to the authorised workspace.

## 2. Route awareness

For a planned route, Synoptic should display:

- roadblocks;
- checkpoints where publicly documented;
- border and crossing status;
- road closures;
- damaged roads and bridges;
- flooded or blocked routes;
- reported conflict incidents;
- recent explosions or attacks;
- public reports of armed presence;
- militia or faction activity reported near the area;
- official advisories;
- humanitarian access restrictions;
- weather and natural hazards;
- hospitals and clinics;
- shelters and aid facilities;
- fuel, water, and communications;
- alternate routes;
- source age;
- source confidence;
- contradictory reports;
- information gaps.

The system must distinguish between:

- official information;
- humanitarian organisation reporting;
- verified public reporting;
- community reports;
- user reports;
- historical information;
- model-generated inference.

## 3. Movement-risk brief

Before departure, Synoptic should produce a movement-risk brief.

It should contain:

- route overview;
- latest known conditions;
- reported hazards;
- recent incidents near the route;
- known closures and access restrictions;
- service availability;
- communication coverage;
- weather;
- alternate routes;
- source list;
- confidence and uncertainty;
- data freshness;
- unresolved questions;
- emergency contacts;
- recommended verification steps.

The brief must use clear language such as:

- “Three recent public reports are associated with this route.”
- “This road closure was last confirmed two hours ago.”
- “Reports regarding the northern crossing conflict.”
- “No current information was found for this segment.”
- “Communications coverage is unknown beyond this point.”

It must never say that a route is guaranteed safe.

## 4. Public armed-presence information

Synoptic may display public, time-stamped, coarse-grained reports of:

- armed checkpoints;
- reported patrol activity;
- public faction presence;
- armed clashes;
- reported territorial changes;
- threats against aid workers;
- public security advisories;
- humanitarian access restrictions.

These reports must show:

- source;
- publication time;
- event time;
- geographic precision;
- collection time;
- confidence;
- corroboration;
- whether the information is historical or current;
- whether the source is independent or syndicated.

The platform must not provide live tactical tracking, targeting, engagement advice, or combat-route optimisation.

## 5. Risk layers

A route view should support separate layers for:

- armed conflict;
- civil unrest;
- crime;
- roadblocks and checkpoints;
- unexploded ordnance and mine warnings;
- abduction or kidnapping warnings;
- natural hazards;
- weather;
- fire;
- flood;
- disease;
- infrastructure failure;
- power;
- water;
- communications;
- medical access;
- humanitarian access;
- border and customs status;
- fuel and supply availability.

Users should be able to enable and disable layers.

Every layer should have a legend, source list, last update, and confidence indicator.

## 6. Route alternatives

Synoptic may generate route alternatives based on:

- public road closures;
- official advisories;
- mapped hazards;
- vehicle constraints;
- bridge and road condition;
- fuel range;
- medical access;
- border status;
- weather;
- communications;
- humanitarian access.

Alternatives must be labelled as information-based options, not safe-route guarantees.

The user must be able to see why a route was recommended or excluded.

The system must never optimise routes for attack, evasion, pursuit, interception, or combat operations.

## 7. Check-ins and convoy status

A movement workspace should support scheduled check-ins.

A team can configure:

- departure confirmation;
- checkpoint confirmation;
- arrival confirmation;
- timed check-ins;
- missed-check-in escalation;
- emergency contact notification;
- status messages;
- location precision;
- offline queueing;
- delayed synchronisation.

Check-ins should support:

- exact location;
- approximate location;
- named place;
- route segment;
- no location;
- text;
- voice;
- photo;
- incident note.

The user controls how much location information is shared and with whom.

## 8. Communications awareness

The movement workspace should track:

- mobile coverage;
- radio coverage;
- satellite communications where configured;
- internet availability;
- known outages;
- power availability;
- charging points;
- public communication centres;
- fallback communication options.

The user should be able to download an offline communications card containing:

- emergency numbers;
- local contacts;
- radio channels where appropriate and authorised;
- medical contacts;
- embassy or consular contacts;
- organisation contacts;
- fallback instructions;
- last known connectivity information.

## 9. Offline route packs

Before departure, users should be able to create an encrypted offline package containing:

- map tiles where licensed;
- route;
- alternate routes;
- road conditions;
- source snapshots;
- official advisories;
- service locations;
- emergency contacts;
- check-in schedule;
- local-language instructions;
- cached reports;
- last update time;
- data-age warnings.

The package should remain useful without network access and should synchronise new information when connectivity returns.

## 10. Low-bandwidth operation

The movement interface must work on unreliable connections.

Required features:

- text-first mode;
- compressed maps;
- optional image and video loading;
- small alert payloads;
- queued check-ins;
- resumable downloads;
- SMS or email gateway where configured;
- local cache;
- delayed upload;
- battery-saving mode;
- Wi-Fi-only media;
- manual refresh;
- explicit sync status.

## 11. Route-change alerts

Users may configure alerts for:

- new incident near the route;
- reported roadblock;
- checkpoint status change;
- crossing closure;
- new official warning;
- hospital or shelter closure;
- communications outage;
- weather threat;
- flood or fire;
- new public report of armed activity;
- contradiction between sources;
- information becoming stale;
- missed convoy check-in.

Every alert should include:

- what changed;
- location;
- time;
- source;
- confidence;
- route segment affected;
- original evidence;
- recommended verification action;
- whether an alternative route exists.

## 12. Community and field reports

Users in the area may submit:

- road conditions;
- roadblocks;
- damaged infrastructure;
- service availability;
- security incidents;
- medical needs;
- shelter capacity;
- supply availability;
- communications status;
- eyewitness observations;
- images;
- video;
- audio;
- documents.

Reports must be labelled as:

- unverified;
- reported by one source;
- corroborated;
- officially confirmed;
- disputed;
- outdated;
- resolved;
- retracted.

A report must not become an official warning automatically.

## 13. Verification

Synoptic should compare route information against:

- official advisories;
- humanitarian organisations;
- local public reporting;
- multiple independent sources;
- mapping data;
- weather and hazard feeds;
- user reports;
- historical conditions;
- source updates.

It should detect when multiple reports are copied from the same origin.

It should show:

- independent source count;
- source types;
- time consistency;
- geographic consistency;
- contradictions;
- first report;
- latest confirmation;
- stale data;
- missing coverage.

## 14. Team coordination

Authorised organisations may use a private movement workspace with:

- role-based access;
- team roster;
- route ownership;
- movement approval;
- check-in monitoring;
- incident logging;
- emergency escalation;
- secure notes;
- task assignments;
- audit history;
- exportable movement record.

Suggested roles:

- movement coordinator;
- team leader;
- driver;
- medical lead;
- security adviser;
- dispatcher;
- reviewer;
- observer.

The system should not expose team movement data publicly.

## 15. Incident logging during movement

A team member should be able to record:

- time;
- route segment;
- approximate location;
- incident type;
- description;
- media;
- affected people;
- road status;
- service status;
- immediate needs;
- follow-up action;
- confidence.

The record should work offline and sync later.

After the movement, the team can generate:

- incident timeline;
- route history;
- source and evidence package;
- lessons learned;
- road condition report;
- humanitarian access report;
- follow-up tasks.

## 16. Language and accessibility

Movement safety should support:

- local-language alerts;
- original-language display;
- translation;
- voice input;
- text-to-speech;
- captions;
- large text;
- high contrast;
- simple controls;
- screen readers;
- offline language packs;
- icons paired with text.

Translated alerts must retain the original alert.

## 17. Private and secure operation

Movement workspaces should support:

- encryption;
- MFA;
- hardware keys;
- scoped access;
- revocable sessions;
- device management;
- encrypted local cache;
- secure exports;
- remote cache deletion where available;
- no third-party analytics;
- configurable location precision;
- explicit sharing controls.

The platform must show users when location, route, or check-in data is being shared.

## 18. Safety boundaries

Synoptic may provide public-source situational awareness and humanitarian movement support.

It must not provide:

- target selection;
- strike planning;
- combat movement;
- engagement recommendations;
- real-time tactical unit tracking;
- weapon employment;
- interception planning;
- assistance evading detection during combat;
- unauthorised restricted-source access.

## 19. Completion criteria

Humanitarian Movement Safety is complete when a user can:

1. define a movement plan;
2. load the route and destination;
3. see current public information around the route;
4. identify reported roadblocks and closures;
5. see recent conflict and hazard reports;
6. inspect public reports of armed presence with timestamps and confidence;
7. compare alternate routes;
8. find hospitals, shelters, aid, fuel, water, and communications;
9. download an encrypted offline route pack;
10. receive low-bandwidth route-change alerts;
11. submit delayed field reports;
12. use scheduled check-ins;
13. coordinate privately with an authorised team;
14. generate a post-movement evidence and incident report;
15. understand exactly what is known, stale, uncertain, or missing.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

End source copy.


### LAPTOP_TESTING.md

Original source copy, synchronized from main:

# Synoptic laptop test build

This is the current source-run test version. It requires Python 3.11+ and Node.js/npm for the frontend build. No paid API keys are required for the default workspace.

## Linux/macOS

```bash
git clone https://github.com/andreipath26/Synoptic.git
cd Synoptic
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[test]"
cd frontend
npm ci
npm run build
cd ..
SYNOPTIC_AUTO_INGEST=1 SYNOPTIC_SCHEDULER_ENABLED=1 uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000/` for the dashboard and `http://127.0.0.1:8000/docs` for the API.

## Windows PowerShell

```powershell
git clone https://github.com/andreipath26/Synoptic.git
cd Synoptic
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
cd frontend
npm ci
npm run build
cd ..
$env:SYNOPTIC_AUTO_INGEST = "1"
$env:SYNOPTIC_SCHEDULER_ENABLED = "1"
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## Verify before testing

```bash
pytest
```

The application stores its SQLite database in `synoptic.db` by default. To keep it elsewhere, set `SYNOPTIC_DATABASE` to an explicit path.

This is a development/test build, not yet a signed desktop installer. The default World Now workspace includes free public sources and records source failures individually; paid providers are not required.

End source copy.


### LIVE_STREAMING.md

Original source copy, synchronized from main:

# Live Source and Streaming Model

Al Jazeera is an example of a live broadcaster, not a Synoptic-specific dependency.

Synoptic should support live sources from any provider when the stream is publicly accessible or the user has authorised access.

## Supported live-source types

- official broadcaster live pages;
- official embedded players;
- HLS streams;
- MPEG-DASH streams;
- WebRTC streams;
- RTMP or SRT sources where a compatible server-side gateway is configured;
- YouTube Live;
- Twitch;
- public community streams;
- public radio streams;
- podcasts and live audio;
- webcams;
- user-owned cameras;
- user-provided authenticated streams;
- local network streams;
- event livestreams;
- government and public-service streams.

## Generic live-source configuration

A live source should contain:

- provider name;
- channel or stream name;
- official page URL;
- player or embed URL;
- direct manifest URL when permitted;
- protocol;
- modality;
- language;
- region availability;
- authentication method;
- DRM requirement;
- captions;
- programme schedule or EPG;
- thumbnail;
- current status;
- fallback sources;
- user notes;
- terms and access notes.

## Playback strategy

Synoptic should use the least invasive supported method:

1. authorised official embed;
2. official player page;
3. browser playback of a permitted HLS/DASH/WebRTC stream;
4. authenticated user-provided stream;
5. external-link fallback when embedding or playback is unavailable.

Synoptic must not automatically copy, record, proxy, restream, scrape, or redistribute third-party broadcasts.

A live source that is geo-blocked, DRM-protected, login-protected, or not authorised for embedding should open through the provider's official page or be marked unavailable. Users may provide their own credentials or stream URL where they have the right to do so.

## Live-source registry

The platform should maintain a connector registry rather than hard-coding one broadcaster.

Examples of registry entries:

- international news broadcaster;
- national public broadcaster;
- regional broadcaster;
- financial news channel;
- technology event stream;
- scientific conference;
- sports or cultural event;
- emergency/public-service channel;
- local webcam;
- community stream;
- radio station;
- user-owned camera.

The user can add a provider by:

- selecting a known provider;
- pasting an official live page;
- pasting an authorised stream URL;
- importing a playlist or channel;
- adding credentials;
- creating a custom connector.

## Dashboard behavior

The live panel should support:

- multiple simultaneous live sources;
- one primary source;
- source switching;
- picture-in-picture;
- audio-only mode;
- captions;
- schedule;
- current programme;
- next programme;
- stream health;
- region/access status;
- source provenance;
- open official page;
- user enable/disable;
- fallback source selection.

The user may create a live-source group such as:

- World News;
- Local News;
- Financial Markets;
- Technology;
- Science;
- Emergency Services;
- Sports;
- Custom.

## Live stream and monitoring relationship

A live stream is not only a video tile.

When permitted, Synoptic can separately collect:

- programme metadata;
- captions;
- transcripts;
- timestamped events;
- links from the official page;
- related articles;
- schedule changes;
- stream availability;
- user-created notes.

The stream remains the live source. Derived transcripts, events, and notes become searchable observations linked to timestamps.

## Free-first operation

The live-source layer must work without paid data providers when users supply public official streams or public live pages.

Paid services may be added for:

- commercial stream directories;
- premium channels;
- authenticated enterprise streams;
- hosted transcription;
- translation;
- caption generation;
- archive access;
- media intelligence.

Paid services must remain optional.

## Important limitation

“Any live source” means Synoptic should have a generic mechanism for any compatible, accessible, and authorised source. It cannot guarantee playback for a stream that is:

- not publicly accessible;
- geo-restricted;
- DRM-protected without a supported licence;
- blocked by the provider;
- available only inside a proprietary application;
- prohibited from embedding or automated access.

In those cases Synoptic should show the source, explain the limitation, and provide the official fallback link.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

End source copy.


### NON_CENSORSHIP_AND_USER_CONTROL.md

Original source copy, synchronized from main:

# Non-Censorship and User-Control Policy

## Core principle

Synoptic must not decide what a user is allowed to research based on political opinion, controversy, ideology, country, religion, institution, or subject matter.

The user defines the research scope.

If a user wants to follow or research a field, person, organisation, incident, movement, technology, conflict, theory, public controversy, or obscure subject, Synoptic should support that request.

## What Synoptic must not do

Synoptic must not:

- maintain hidden political blacklists;
- suppress sources because they are controversial;
- force a preferred narrative;
- remove a source solely because it is unpopular;
- hide inconvenient claims;
- silently downgrade a source because of ideology;
- decide that a topic is too sensitive for research;
- prevent searches based only on subject matter;
- delete collected evidence because it is uncomfortable;
- label disputed information as false without showing the evidence;
- pretend that unavailable information was never requested;
- silently replace a source with a different source.

## User control

The user controls:

- topics;
- sources;
- keywords;
- exclusions;
- languages;
- geographic scope;
- modalities;
- ranking preferences;
- source weighting;
- alerts;
- retention;
- dashboard layout;
- research visibility;
- AI providers;
- local versus external processing;
- whether to use automatic source discovery;
- whether to accept discovered sources.

Any automatic filter must be visible, editable, and disableable.

## Neutral collection

Synoptic should collect and present:

- official sources;
- independent sources;
- local sources;
- specialist sources;
- opposing viewpoints;
- primary documents;
- secondary analysis;
- public criticism;
- minority perspectives;
- disputed claims;
- corrections;
- source disagreement.

The system should show provenance and evidence rather than deciding what the user is permitted to see.

## Ranking transparency

Ranking may use relevance, recency, source diversity, corroboration, user preferences, and event activity.

The ranking explanation must be visible.

Users should be able to:

- sort chronologically;
- view all matching results;
- disable relevance ranking;
- change source weights;
- inspect excluded results;
- turn off deduplication;
- expand clustered items;
- view low-confidence and contradictory results;
- export the complete result set.

No source should be hidden solely because a model considers it unreliable. The system can display reliability indicators and evidence quality, but the user decides how to interpret them.

## Availability transparency

If information cannot be collected, Synoptic must explain why:

- source unavailable;
- network blocked;
- region restricted;
- authentication required;
- paywall;
- provider API limit;
- robots or terms restriction;
- connector failure;
- content removed;
- source not found;
- user has not enabled the required route.

The system should offer alternatives where available, but must never hide the failure.

## Security is not editorial censorship

Synoptic may still protect the application from technical threats such as:

- malware uploaded as a file;
- stolen credentials;
- database compromise;
- unauthorised access;
- malicious code execution;
- secret leakage;
- destructive automation;
- denial of service.

These are controls on how the software operates, not restrictions on what the user may research.

The platform should not turn technical safeguards into viewpoint filtering.

## Private and confidential material

Users may choose to research private or confidential material inside an isolated workspace. That is a user-controlled privacy mode, not a censorship mechanism.

Private material must not become public automatically.

The user controls whether material is:

- private;
- shared with a team;
- shared with a recipient;
- published;
- exported;
- deleted.

## Policy outcome

Synoptic is an open research tool.

Its rule is:

> Do not censor the user's research scope. Show the sources, explain the evidence, disclose uncertainty, and let the user decide.

The platform should be transparent about access limitations and technical safety boundaries without restricting lawful subject matter.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

End source copy.


### OSINT_CAPABILITIES.md

Original source copy, synchronized from main:

# Synoptic OSINT Capability Specification

Synoptic should provide a broad, lawful, evidence-preserving OSINT capability.

OSINT means intelligence produced from publicly available, legally accessible information. Synoptic must not treat OSINT as permission to access private accounts, bypass authentication, exploit systems, dox people, or conduct unauthorised surveillance.

## 1. OSINT collection

Synoptic should collect and organise publicly accessible information from:

- websites;
- RSS and Atom;
- sitemaps;
- search results where permitted;
- public APIs;
- public documents;
- public reports;
- public datasets;
- newsrooms;
- government portals;
- scientific repositories;
- public repositories;
- software release pages;
- public social and federated sources;
- podcasts;
- video channels;
- livestream metadata;
- public images;
- maps and geospatial datasets;
- public company records;
- public regulatory records;
- public court and legislative information where legally available;
- public infrastructure records;
- user-provided files and URLs.

Every collection job must retain source URL, collection time, access route, source type, content hash, and processing history.

## 2. Source discovery

Given a subject, entity, location, domain, organisation, incident, or question, Synoptic should discover:

- official sources;
- primary documents;
- specialist publications;
- local sources;
- regional sources;
- technical sources;
- academic sources;
- public datasets;
- relevant social accounts;
- public video and podcast channels;
- related organisations;
- source citations;
- alternate terminology;
- translations and aliases.

Discovered sources must be ranked by relevance, authority, freshness, independence, geographic coverage, accessibility, and duplication.

The user must see why each source was discovered and be able to approve or reject it.

## 3. Entity and identity research

Synoptic should support public-source research on:

- organisations;
- companies;
- products;
- software projects;
- public officials;
- public figures;
- researchers;
- authors;
- publishers;
- domains;
- accounts;
- locations;
- events;
- aliases and names.

Entity resolution should support:

- aliases;
- spelling variants;
- translations;
- usernames;
- organisation names;
- domain relationships;
- public biographies;
- public affiliations;
- employment and publication history;
- source-backed relationships;
- confidence and ambiguity.

The platform must avoid automatically merging people or entities solely because names look similar.

It must not be used to expose private individuals, publish personal addresses, or create harassment dossiers.

## 4. Company and organisation intelligence

For public organisations and companies, Synoptic can track:

- official websites;
- leadership pages;
- public filings;
- press releases;
- public contracts;
- public procurement;
- regulatory actions;
- public financial information;
- product announcements;
- hiring pages;
- research publications;
- public repositories;
- suppliers and partners;
- subsidiaries;
- acquisitions;
- ownership records where public;
- public controversies;
- public litigation;
- geographic operations.

Every relationship should be sourced and time-bounded.

## 5. Domain and internet infrastructure OSINT

A defensive, passive infrastructure module may collect:

- RDAP and WHOIS records where available;
- DNS records;
- nameservers;
- mail records;
- certificate transparency records;
- public certificate metadata;
- ASN and BGP information;
- IP ownership;
- public hosting relationships;
- subdomain data from permitted passive sources;
- public software banners and metadata;
- public vulnerability advisories;
- public incident disclosures;
- public security.txt files;
- public repository references.

This module must be passive by default.

It must not perform:

- unauthorised port scanning;
- exploitation;
- credential attacks;
- vulnerability exploitation;
- stealth probing;
- bypassing access controls.

Active security testing belongs in a separately authorised security tool, not in Synoptic's general OSINT mode.

## 6. Social and community OSINT

Where access is permitted, Synoptic can monitor:

- public posts;
- public profiles;
- public channels;
- public forums;
- public communities;
- public comments;
- public hashtags;
- public discussions;
- public links;
- repost and citation relationships.

The system should preserve:

- post URL;
- author identity as displayed publicly;
- publication time;
- edit/deletion status where available;
- engagement metadata;
- media attachments;
- conversation context;
- source platform;
- collection time.

Privacy boundaries must be clear. Synoptic should not encourage mass profiling of private individuals.

## 7. Image and video intelligence

Synoptic should support:

- metadata extraction;
- OCR;
- captions;
- transcript generation;
- keyframes;
- scene changes;
- timestamped claims;
- visible text;
- logos and objects;
- public location clues;
- image similarity;
- perceptual hashes;
- reverse-image-search providers where the user supplies access;
- source-history comparison;
- edit and reupload tracking;
- frame-by-frame annotations.

Derived findings must link to the exact image region, video frame, or timestamp.

The system must distinguish:

- observed visual content;
- OCR;
- model interpretation;
- user annotation;
- verified external evidence.

## 8. Geospatial OSINT

Synoptic should support public geospatial research through:

- maps;
- open street data;
- satellite or aerial imagery where licensed;
- public transport data;
- weather;
- natural-disaster feeds;
- public infrastructure;
- addresses and places;
- administrative boundaries;
- land-use data;
- event locations;
- historical imagery where available;
- user-provided coordinates;
- geotagged public material.

Capabilities should include:

- map layers;
- coordinate lookup;
- geocoding through optional providers;
- reverse geocoding;
- proximity search;
- geofences;
- location timelines;
- route and distance analysis;
- source-linked map markers;
- uncertainty radius;
- historical comparison.

The system must not invent precise locations from weak evidence.

## 9. Document and public-record research

Synoptic should support:

- government reports;
- court documents;
- regulatory filings;
- procurement records;
- policy documents;
- research papers;
- corporate reports;
- public meeting minutes;
- budgets;
- legislation;
- technical standards;
- public datasets;
- archived webpages.

Processing should preserve:

- document version;
- publication date;
- page number;
- section;
- table;
- figure;
- source URL;
- download time;
- document hash;
- extracted text;
- OCR status;
- translation status.

## 10. Repository and technical OSINT

Synoptic should track public code and technical ecosystems:

- repositories;
- commits;
- branches and releases;
- issues;
- pull requests;
- security advisories;
- package releases;
- dependency changes;
- maintainers;
- documentation;
- standards;
- technical papers;
- changelogs;
- CVEs and advisories;
- public build artifacts.

Users should be able to follow a technology, project, organisation, package, vulnerability class, or ecosystem.

## 11. Timeline reconstruction

Synoptic should reconstruct events from multiple sources.

A timeline should include:

- first known observation;
- publication and collection times;
- event time where different;
- source sequence;
- updates;
- corrections;
- deleted or unavailable items;
- corroboration;
- contradictions;
- confidence;
- gaps;
- related entities;
- user annotations.

The timeline must distinguish what happened from when someone reported it.

## 12. Claim and narrative analysis

Synoptic should let users track claims.

A claim may be:

- supported;
- partially supported;
- contradicted;
- unresolved;
- superseded;
- withdrawn;
- user-entered;
- source-stated;
- model-generated.

Each claim should link to:

- supporting evidence;
- contradicting evidence;
- source statements;
- publication times;
- related claims;
- reviewer notes;
- confidence;
- status history.

The system must not automatically declare a claim true or false without showing the evidence.

## 13. Source triangulation

For important findings, Synoptic should compare:

- independent sources;
- first-party statements;
- eyewitness or local reporting where public;
- official documents;
- specialist analysis;
- media reports;
- historical records;
- visual evidence;
- timestamps;
- geographic consistency;
- technical consistency.

It should identify when multiple sources are simply copying the same origin. Ten syndicated copies do not equal ten independent confirmations.

## 14. Disinformation and manipulation analysis

Synoptic may help users analyse public information quality through:

- duplicate detection;
- source-chain tracking;
- publication timing;
- edited-page history;
- account and content history;
- coordinated phrasing;
- repeated claims;
- missing context;
- image and video reuse;
- conflicting dates;
- suspicious attribution;
- correction history;
- provenance gaps.

This should be presented as evidence and indicators, not as an automatic political truth machine.

## 15. Dark-web and restricted-source boundary

Synoptic should not include unauthorised access to private systems, stolen accounts, credential markets, or illicit data.

If a future module handles publicly reachable onion services or legally obtained restricted material, it must be:

- explicitly enabled;
- isolated;
- legally reviewed;
- source-attributed;
- access-logged;
- subject to strict retention;
- protected against malware;
- separated from ordinary public-source workflows.

The default product should focus on lawful public sources and user-provided material.

## 16. OSINT case management

An OSINT investigation workspace should include:

- case name;
- objective;
- scope;
- legal and ethical constraints;
- entities;
- locations;
- research questions;
- source list;
- collection history;
- evidence;
- claims;
- timeline;
- tasks;
- analysts;
- review states;
- confidence;
- report;
- publication decision;
- retention deadline.

Users should be able to freeze evidence, record changes, and export a complete case bundle.

## 17. OSINT reporting

Reports should support:

- executive summary;
- scope and methodology;
- key findings;
- source table;
- evidence links;
- timeline;
- entity relationships;
- geospatial views;
- confidence and uncertainty;
- limitations;
- competing explanations;
- appendices;
- redaction;
- citation export;
- revision history.

Reports must label:

- directly observed information;
- source claims;
- analyst assessments;
- model-generated text;
- unresolved issues.

## 18. OSINT automation

Users may automate:

- source discovery;
- source health checks;
- entity updates;
- domain certificate changes;
- new releases;
- new public filings;
- new videos;
- new papers;
- new public incidents;
- timeline updates;
- contradictions;
- source disappearance;
- report generation;
- scheduled briefings.

Automation must show the trigger, input, processing, output, and action taken.

## 19. OSINT safety controls

The platform must include:

- consent and privacy warnings;
- source-use restrictions;
- public/private workspace boundaries;
- anti-doxxing controls;
- restricted personal-data handling;
- rate limits;
- audit logs;
- safe file processing;
- malware isolation;
- retention controls;
- role permissions;
- abuse reporting;
- export redaction;
- publication review;
- clear legal and ethical boundaries.

## 20. OSINT completion criteria

Synoptic has a rounded OSINT capability when users can:

- define an investigation or monitoring objective;
- automatically discover relevant public sources;
- collect text, video, audio, images, documents, APIs, repositories, and geospatial data;
- resolve entities without careless identity merging;
- reconstruct timelines;
- map relationships;
- compare perspectives;
- triangulate evidence;
- track claims;
- identify contradictions and provenance gaps;
- monitor passive infrastructure data;
- collaborate securely;
- generate a cited report;
- preserve an auditable evidence package;
- work without paid providers;
- run locally or on a self-hosted server;
- operate within clear legal, privacy, and safety boundaries.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

End source copy.


### PLATFORM_COMPLETION_SPEC.md

Original source copy, synchronized from main:

# Synoptic Platform Completion Specification

This document adds the remaining platform capabilities required for Synoptic to become a complete, dependable, cross-platform information system.

## 1. Universal search and evidence-linked answers

Synoptic should search across every supported modality:

- articles;
- webpages;
- RSS and Atom;
- video transcripts;
- audio transcripts;
- PDFs;
- office documents;
- images and OCR;
- repositories;
- APIs;
- notes;
- annotations;
- claims;
- timelines;
- incidents;
- research projects;
- local files.

Search should support:

- exact terms;
- phrases;
- Boolean logic;
- entity searches;
- semantic similarity;
- date ranges;
- source filters;
- modality filters;
- location filters;
- language filters;
- workspace filters;
- evidence type;
- confidence;
- saved searches.

Users should be able to ask questions over their collected evidence.

Answers must:

- cite the exact supporting observations;
- link to the original source;
- show timestamps or page locations;
- distinguish facts from inference;
- identify contradictory evidence;
- disclose whether a local or external model was used;
- state when evidence is insufficient;
- work without AI through normal search and filtering.

## 2. Multilingual support

Synoptic should support information across languages.

Capabilities should include:

- language detection;
- language-aware tokenisation;
- translated search terms;
- synonyms and aliases across languages;
- optional machine translation;
- original and translated text side by side;
- source-language filtering;
- multilingual topic matching;
- language-specific ranking;
- translation provenance;
- user-selected preferred languages.

Original material must always remain available. Translations are derived content and must be labelled as such.

External translation providers must be optional. Local translation models should be supported where practical.

## 3. Geospatial intelligence

Synoptic should treat location as a first-class property.

Capabilities should include:

- location extraction;
- place/entity disambiguation;
- coordinates;
- country, region, city, and neighbourhood;
- geofenced workspaces;
- map views;
- location timelines;
- nearby-source discovery;
- region-specific alerts;
- affected-area views;
- travel or movement observations where source data supports them.

Location claims must include their source and confidence. The system must not invent precise coordinates from vague text.

## 4. Time-series analysis

Synoptic should make change visible over time.

Capabilities should include:

- activity volume;
- topic frequency;
- entity mentions;
- source activity;
- event velocity;
- first and last appearance;
- recurring patterns;
- sudden spikes;
- quiet periods;
- historical comparisons;
- before-and-after views;
- time-window filters;
- scheduled snapshots;
- change-point suggestions.

Charts must link back to the observations behind them.

## 5. Perspective and source comparison

Synoptic should help users compare perspectives without pretending that one numeric score represents truth.

The system can compare:

- geographic coverage;
- source type;
- institutional versus independent sources;
- first-party versus secondary reporting;
- language;
- publication timing;
- terminology;
- framing;
- omitted or emphasised facts;
- corroboration;
- contradictions.

The UI should show why sources differ and allow users to inspect each original source.

It must not automatically label a source as true or false solely from political orientation, popularity, or volume.

## 6. Source catalog and sharing

Synoptic should support reusable source collections.

Users and organisations may create:

- source packs;
- connector packs;
- field templates;
- research templates;
- alert templates;
- dashboard layouts;
- investigation workflows;
- public source directories.

Every shared pack should include:

- creator;
- version;
- sources;
- permissions;
- update history;
- license;
- access requirements;
- paid-provider dependencies;
- known limitations;
- import and removal controls.

Users must be able to inspect a pack before installing it.

## 7. CLI, API, MCP, and automation

Synoptic should be usable from other tools.

Interfaces should include:

- REST API;
- WebSocket or Server-Sent Events;
- command-line interface;
- Python client;
- webhooks;
- scheduled jobs;
- automation actions;
- MCP server;
- export pipelines;
- local scripting;
- event subscriptions.

Users should be able to:

- create and update workspaces;
- add sources;
- trigger ingestion;
- search observations;
- fetch evidence;
- create research tasks;
- export reports;
- subscribe to alerts;
- query timelines;
- integrate Synoptic with other assistants and systems.

API access must use scoped credentials, rate limits, audit logs, and revocation.

## 8. Browser and mobile capture

Users should be able to capture material while browsing.

Planned capture tools:

- browser extension;
- bookmarklet;
- share target;
- mobile share sheet;
- screenshot capture;
- selected-text capture;
- page archiving where permitted;
- video URL capture;
- podcast episode capture;
- local file import;
- note and annotation capture.

Captured material should record:

- original URL;
- title;
- source;
- timestamp;
- selected text;
- screenshot where applicable;
- user note;
- workspace;
- tags;
- access and licensing state.

## 9. Personal knowledge layer

Synoptic should connect monitoring with the user's own information.

Optional integrations:

- browser bookmarks;
- email;
- newsletters;
- calendars;
- task managers;
- local notes;
- Markdown repositories;
- Obsidian;
- Notion;
- local folders;
- exported chats;
- personal databases;
- project management tools.

Personal content must remain private by default and must not be sent to external providers without explicit permission.

## 10. Data governance

Organisations need control over data lifecycle and access.

Capabilities should include:

- retention policies;
- deletion schedules;
- legal holds;
- consent records;
- source terms;
- data classification;
- workspace-level policies;
- user access reviews;
- data export;
- data deletion;
- audit logs;
- data residency configuration;
- backup retention;
- incident response records;
- report access history.

Sensitive modes, including whistleblowing, need separate policies and isolated storage.

## 11. Administration and observability

Administrators need to understand system health.

The administration layer should expose:

- connector status;
- job queues;
- retries;
- failure reasons;
- source latency;
- rate limits;
- storage use;
- processing duration;
- worker health;
- memory and CPU use;
- database health;
- notification delivery;
- API usage;
- plugin activity;
- audit events;
- backup status;
- migration status.

Diagnostics should not leak source content, private queries, credentials, or whistleblower identity.

## 12. Backup and disaster recovery

Synoptic must be recoverable.

Required capabilities:

- encrypted backups;
- scheduled backups;
- manual backups;
- portable workspace bundles;
- restore verification;
- restore drills;
- database migration tooling;
- version compatibility;
- rollback procedures;
- configuration export;
- secrets recovery policies;
- backup retention;
- selective workspace restore.

A backup that has never been restored successfully must not be considered reliable.

## 13. Abuse prevention

Synoptic may be used for sensitive monitoring, so abuse controls are required.

The platform should address:

- harassment monitoring;
- stalking;
- doxxing;
- mass surveillance;
- malicious source submissions;
- credential theft;
- malware uploads;
- abusive shared workspaces;
- automated spam;
- impersonation;
- unauthorised data collection;
- dangerous publishing.

Controls should include:

- permissions;
- source and workspace visibility;
- rate limits;
- abuse reporting;
- audit logs;
- safe file processing;
- deletion;
- blocked source types;
- admin review;
- consent and privacy warnings;
- safeguards for high-risk features.

The platform should support legitimate public-interest research without becoming a general-purpose surveillance system.

## 14. Accessibility and internationalisation

The entire product should support:

- keyboard navigation;
- screen readers;
- semantic labels;
- high-contrast mode;
- reduced motion;
- scalable text;
- accessible charts;
- captions;
- transcripts;
- colour-independent status;
- right-to-left languages;
- localised dates and numbers;
- timezone-aware timestamps;
- multiple interface languages;
- translated onboarding and help.

## 15. Trust and transparency

Synoptic should explain itself.

Users should be able to see:

- why an item appeared;
- what rule matched;
- which sources were used;
- which sources were unavailable;
- when data was last collected;
- whether data is stale;
- what transformations occurred;
- which model or provider was used;
- what evidence supports an answer;
- what evidence contradicts it;
- what the system does not know.

The product must prefer visible uncertainty over false precision.

## 16. Packaging and deployment

Synoptic should be deployable as:

- local web application;
- desktop application;
- progressive web application;
- mobile application;
- headless server;
- Docker container;
- Docker Compose stack;
- VPS installation;
- home server;
- NAS installation;
- offline bundle;
- organisation-controlled deployment.

Every deployment mode should support:

- upgrades;
- migrations;
- backups;
- health checks;
- logs;
- configuration export;
- rollback where practical;
- data portability.

No deployment should require the hosted Synoptic service to remain available.

## 17. Final product architecture

The complete platform should have these layers:

1. source discovery;
2. connector registry;
3. access-resilience layer;
4. ingestion and scheduling;
5. raw observation storage;
6. parsing and normalisation;
7. evidence and provenance;
8. deduplication and event clustering;
9. knowledge graph;
10. relevance and rules engine;
11. research and incident workspaces;
12. universal search;
13. optional AI processing;
14. alerts and automation;
15. collaboration and permissions;
16. reporting and publishing;
17. administration and observability;
18. backups and recovery;
19. web, desktop, mobile, and API clients.

## 18. Recommended completion order

### Before the dashboard

1. universal observation model;
2. evidence and provenance;
3. connector interface;
4. source discovery;
5. scheduler and job system;
6. source health and access resilience;
7. event clustering;
8. entity and relationship model;
9. Follow, Research, Incident, Field, and Idea models;
10. rules and automation;
11. universal search;
12. evidence-linked answers;
13. alerts and briefings;
14. local document and media ingestion;
15. tests, migrations, backup, and recovery.

### After the backend spine

16. source manager;
17. research workspace;
18. timeline and map views;
19. evidence and verification views;
20. configurable dashboard;
21. collaboration;
22. report builder;
23. deterministic research command layer;
24. evidence packets and constrained-model adapter;
25. browser and mobile capture;
26. voice command and spoken research mode;
27. CLI, API, MCP, and integrations;
25. desktop and mobile packaging;
26. public/private publishing;
27. source catalog and plugin ecosystem.


## 20. Deterministic research, evidence, and constrained-model architecture

Synoptic must treat deterministic research as the primary product path. ALICE/AIML, RiveScript, ChatScript, ELIZA, and finite-state dialogue systems are reference patterns for the rule and conversation layer, not replacements for Synoptic's evidence platform.

The research pipeline is:

```text
source
  -> raw observation
  -> normalized item
  -> item version
  -> evidence fragments
  -> deterministic entities, locations, dates, and numbers
  -> claims, clusters, relationships, and timelines
  -> research questions and reports
```

The current `items` table is a searchable derived record. The completed model must also preserve:

- raw observations;
- item versions;
- exact evidence fragments;
- source and copy lineage;
- claims;
- entities and locations;
- relationships;
- timeline events;
- research projects and questions;
- hypotheses;
- annotations;
- contradictions;
- reports and exports.

Every evidence-backed result must retain its source URL or local reference, publication and collection timestamps, exact text/table/page/slide/timestamp/image-region location where available, transformations applied, and whether it is directly observed, deterministically extracted, model-generated, user-entered, or unresolved.

### Deterministic conversation and command layer

Extend the rule/matching service into a deterministic command layer supporting:

- exact commands and aliases;
- keyword and concept groups;
- wildcards and regular expressions;
- topics, entities, locations, and date ranges;
- source, language, modality, and workspace filters;
- finite-state multi-step research workflows;
- session variables;
- explicit fallbacks;
- explainable rule matches.

Examples include:

- “Compare renewable energy in France and India.”
- “Show what changed in this workspace this week.”
- “Save this item as evidence for question three.”
- “Find contradictory claims about this company.”

The deterministic layer must execute basic commands without a model.

### Constrained small-model layer

AI remains optional. When enabled, a small local model may receive only a bounded evidence packet containing a user question, selected evidence, source metadata, calculated values, and known conflicts.

Permitted model tasks:

- structured field extraction;
- evidence classification;
- claim grouping;
- contradiction explanation;
- answering a question from supplied evidence;
- short cited synthesis;
- identifying unanswered questions.

The model must return structured output containing supporting evidence IDs, contradictory evidence IDs, uncertainty, inference status, and unanswered questions. It must not browse unrestricted material, invent sources, replace original evidence, silently discard contradictions, or make Synoptic unusable when disabled.

The deterministic path must provide search, filtering, comparison, aggregation, timelines, tables, evidence inspection, and exports without model inference.

### Global and multilingual coverage

Research must not be dominated by English-language or single-country sources. Source and observation records must track country, region, language, script, publisher type, source ownership, primary/secondary status, original/translated status, timezone, and geographic scope.

Synoptic must expose coverage gaps and source-lineage duplication. Translations and syndicated copies must not count as independent corroboration. Users must be able to inspect original and translated evidence side by side.

## 21. Voice command and spoken research mode

Synoptic should provide a voice interface for issuing commands and asking research questions.

Voice mode must have three levels:

1. **Push-to-talk command mode** — default, privacy-preserving, and usable with no always-on listener.
2. **Voice research mode** — transcribes a spoken research question, runs the same deterministic query pipeline as text, and reads or displays the cited result.
3. **Optional hands-free mode** — user-enabled only, with an explicit microphone indicator, pause control, local processing preference, and immediate disable control.

Speech input must be provider-neutral:

- browser or operating-system speech recognition when available;
- optional local `whisper.cpp` or equivalent worker;
- optional user-configured remote speech-to-text provider;
- typed-input fallback when speech is unavailable.

The transcript must be preserved as an input record and linked to the resulting command, query, evidence packet, and report. Original audio must be retained only when the user explicitly enables recording.

Voice commands must pass through the same deterministic rule engine as typed commands. They must support:

- create or select a workspace;
- add or discover a source;
- start ingestion;
- search and filter evidence;
- compare entities, countries, dates, or sources;
- save and annotate evidence;
- create research questions;
- build timelines;
- identify contradictions;
- generate or export a cited report;
- read the current result aloud.

Actions that delete data, publish material, transmit private content, change credentials, or trigger external side effects require explicit confirmation. Voice recognition errors must never silently perform destructive or sensitive actions.

Speech output is optional and must be provider-neutral:

- browser/system text-to-speech;
- optional local Piper or equivalent voice;
- optional user-configured remote provider;
- visible text and citations always remain available.

Voice mode must work without an LLM. Spoken commands are transcribed, normalized, matched, validated, and executed deterministically. A small model may be used only for bounded research synthesis after evidence selection.

Required voice audit data includes:

- transcript;
- recognized language;
- recognition provider;
- confidence where available;
- interpreted command;
- confirmation state;
- execution result;
- cited evidence;
- whether audio was stored or discarded.


## 19. Completion definition

Synoptic is complete when a user can:

- describe anything they want to follow or research;
- have Synoptic discover relevant sources;
- collect text, video, audio, images, documents, APIs, live streams, repositories, and local material;
- search and compare the collected evidence;
- detect events, relationships, and changes;
- investigate incidents or ideas;
- collaborate safely;
- receive alerts and briefings;
- create a defensible report;
- publish only what they choose;
- work offline or through resilient routes;
- preserve privacy;
- back up and restore their workspace;
- run the system locally, on a server, or on a mobile/desktop client;
- remain useful without paid data providers or external AI.



## 22. God’s Eye View architectural integration

The live God’s Eye View repository has been audited as an architectural reference. Synoptic must adopt the following patterns while remaining a deterministic, free-first research platform:

- declarative source manifests with coverage, limits, freshness, fallback, attribution, licence, credentials, and kill-switch metadata;
- provider adapters that return normalized snapshots rather than leaking upstream response formats;
- explicit current, stale, partial, fallback, degraded, and unavailable states;
- raw observations, item versions, evidence fragments, claims, entities, locations, timelines, contradictions, and source lineage;
- one typed query/action tool catalog with schemas, structured results, stable errors, cancellation, and interceptors;
- separate tool surfaces for internal workflows, API, MCP, CLI, voice, and administration;
- workflow definitions separated from tool implementations and run records;
- run lifecycle with queued, running, succeeded, failed, and cancelled states;
- immutable renderer-neutral research artifacts;
- explicit point, line, polygon, corridor, area, route, and global scopes;
- geocoded locations with ambiguity, confidence, temporal validity, and source evidence;
- deterministic OSRM/Valhalla-style routing and reachability behind a provider interface;
- transport-neutral voice sessions with push-to-talk, cancellation, confirmation, transcripts, and audit records;
- voice as an interface to the deterministic command layer, not a separate AI assistant;
- MCP as a thin adapter around the canonical tool catalog;
- fixed provider registries, SSRF protection, redirect validation, quotas, timeouts, byte limits, and server-side credentials;
- machine-readable licence and attribution governance for every source;
- lazy loading, bounded queues, provider budgets, cache policy, and workload-aware resource adaptation;
- contract, fixture, deterministic integration, security-negative, geospatial, voice, browser, deployment, and recovery tests.

The full phase-by-phase plan is maintained in [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md). No God’s Eye View data, visual stack, cloud voice dependency, or provider-specific implementation is to be imported wholesale without separate technical, security, and licensing review.


## 23. AlternativeTo six-product integration

The God’s Eye View alternative audit expands the completion requirements with:

- normalized event records separate from source items;
- source-family and syndication-aware deduplication;
- deterministic verification states and downgrade/retraction paths;
- reconciliation jobs and historical replay;
- place-and-time research threads;
- geospatial location roles, confidence, and provenance;
- deterministic alerts with corroboration, freshness, geofences, escalation, cooldown, and delivery audit;
- permissioned source/plugin extensions;
- GDELT media-signal ingestion with media-volume bias disclosure;
- durable map layers, user annotations, collections, and visibility controls;
- canonical REST, MCP, CLI, voice, and scheduled-job surfaces;
- optional forecast records with probability history and Brier scoring, kept separate from observed facts;
- source-licence, privacy, security, and resource governance.

The full product-by-product findings and implementation sequence are in [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).


## 24. First-class forecasting

Forecasting is a required Synoptic product subsystem, not merely an optional AI feature.

Synoptic must forecast future incidents, conflicts, disruptions, hazards, and user-defined outcomes from historical and live evidence while clearly separating:

- observed facts;
- deterministic indicators;
- hypotheses;
- forecast probabilities;
- model interpretations;
- resolved outcomes.

The inference-free forecasting path must support explainable historical and live indicators, including event frequency, recurrence, velocity, escalation, geographic spread, source independence, corroboration, seasonality, change points, persistence, missing-data penalties, and leading indicators.

Every forecast must define a precise question, scope, outcome, horizon, baseline, evidence snapshot, assumptions, counterevidence, method, probability, uncertainty, resolution criteria, and later outcome. Forecasts must be versioned and calibrated with backtesting, Brier scores, reliability diagrams, and performance by domain, geography, horizon, and methodology.

Model-assisted forecasting is optional and must be bounded, validated, provenance-linked, and visibly distinct from deterministic forecasting. Synoptic must never present forecasts as certainties or operational guarantees.


## 25. Complete capability and operational scope

Synoptic is a general-purpose, local-first, free-first information, research, incident, field, idea, and forecasting platform. Its five shared workflow modes are Follow, Research, Incident, Field, and Idea.

Completion now also requires:

- multimodal and repository source coverage;
- exact evidence locators and full provenance;
- source-family independence and verification;
- event/entity/location/timeline modelling;
- humanitarian and disaster coordination;
- offline field workflows and queued synchronization;
- secure tip-line isolation;
- MISP/OpenCTI interoperability where appropriate;
- route-aware geospatial analysis;
- deterministic alerts and forecast calibration;
- REST, MCP, CLI, voice, and deployment parity;
- honest free-first and model-disabled operation.

The platform must remain public-interest research and coordination software, not a tactical targeting system, intrusion framework, covert surveillance system, or safety guarantee. The full scope and revised implementation order are maintained in [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

## Sequence status

Any phases, batches, implementation orders, or rollout sequences written in this supporting document are historical or subject-specific source material. The only active implementation sequence is in [ROADMAP.md](ROADMAP.md).

End source copy.


### PLATFORM_IMPLEMENTATION_LEDGER.md

Original source copy, synchronized from live main:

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
| Search | Partial | SQLite FTS and deterministic source/language/country/date filtering exist; universal modality, Boolean, semantic, location, evidence, and confidence search do not. |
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
| Timelines/time series/change points | Partial | Basic timeline API exists; activity, spikes, comparisons, snapshots, and change points do not. |
| Source/perspective comparison | Planned | Source metadata/coverage metrics exist; framing, omissions, comparison, and diversity controls do not. |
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

P0-015 — COMPLETE: browser voice commands now require preview and explicit confirmation, enforce stale-session protection and cancellation, and record a workspace-scoped audit trail. See the P0-015 completion record below.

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

End source copy.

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

P0-015 — COMPLETE: browser voice commands now require preview and explicit confirmation, enforce stale-session protection and cancellation, and record a workspace-scoped audit trail. See the P0-015 completion record below.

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

End source copy.


### PLATFORM_INTEGRATION_RESEARCH.md

Original source copy, synchronized from main:

# Synoptic Platform Integration Research

## Scope

This document covers what Synoptic needs beyond the already-integrated lightweight feed/source-management work.

The goal is not to add a collection of unrelated applications. The goal is to identify the smallest coherent set of capabilities that makes Synoptic a genuinely global, multilingual, free-first monitoring and research platform.

FreshRSS-derived work is already treated as one ingestion subsystem. This document does not redefine Synoptic as a feed reader.

## Executive decision

Synoptic needs these platform capabilities:

1. A universal observation and evidence model.
2. Full-text search and local indexing.
3. Global, multilingual source discovery.
4. A connector/plugin system.
5. A durable scheduler with retry and backoff.
6. Document, webpage, image, audio, and video extraction.
7. Entity and relationship modelling.
8. Maps and geospatial observations.
9. Free public-data connectors from multiple regions.
10. Alerts and notifications.
11. Offline and low-bandwidth operation.
12. Authentication, secrets management, and encrypted exports.
13. Provenance, corroboration, uncertainty, and source-diversity controls.
14. A deployment profile that stays small by default and adds heavy services only when requested.

The most important non-technical requirement is global coverage. Synoptic must not silently equate “important” with “English-language,” “US-based,” “French,” “Western,” or “major commercial media.”

## Global and non-biased source strategy

### The problem

A dashboard can be technically international while still being biased because it:

- searches only English;
- ranks sources by traffic or popularity;
- uses only US or European APIs;
- translates everything into English before ranking;
- treats one wire service as the truth;
- uses one geopolitical taxonomy;
- silently excludes local or state-aligned media;
- displays coverage volume as importance;
- confuses corroboration with repetition;
- uses a single provider's event labels;
- shows countries with more indexed internet content as more active.

Synoptic must make those failure modes visible and configurable.

### Required source dimensions

Every source must carry structured metadata:

- publication country or territory;
- source operating country or territory;
- language and script;
- regional edition;
- ownership or publisher information where known;
- source type;
- geographic coverage;
- topic coverage;
- editorial or institutional category;
- access method;
- licensing and reuse status;
- collection reliability;
- update frequency;
- known limitations;
- whether the source is primary, secondary, official, community, or user-provided.

A source can cover a country without being located there. Those are different fields and must not be collapsed.

### Global source discovery

Discovery must work from:

- a URL;
- a topic;
- a person or organisation;
- a place;
- a country or territory;
- a language;
- a script;
- an incident;
- an event type;
- a source category;
- a user-provided source list;
- an API key;
- a local file or dataset.

The discovery engine should generate candidates in multiple languages and regions before ranking them. For a topic connected to a place, it should search:

1. local language(s) of the place;
2. regional lingua francas;
3. international languages;
4. neighbouring-country sources;
5. diaspora and transnational sources;
6. official and institutional sources;
7. independent media and community sources;
8. specialist sources;
9. archives and historical sources.

The user must see the discovery queries and candidate reasons. There must be no hidden “global relevance” score that cannot be inspected.

### Source diversity controls

The workspace must support diversity constraints such as:

- minimum number of languages;
- minimum number of countries or territories;
- maximum number of sources from one publisher group;
- minimum number of source categories;
- local-source preference;
- primary-source preference;
- official-source inclusion;
- independent-source inclusion;
- regional balance;
- translation required or disabled;
- English-only mode explicitly selected by the user rather than silently assumed.

Diversity is not the same as truth. The UI should show “source diversity” separately from “evidence strength.”

### Coverage map

Every workspace should be able to display:

- countries and territories represented;
- languages represented;
- sources by region;
- source category distribution;
- gaps caused by unavailable or blocked sources;
- translation coverage;
- sources that are only repeating another source;
- publication delay by region;
- collection failures by region.

A map with no sources from a region must say “no coverage collected,” not “nothing happened there.”

### Global ranking principles

Default ranking must not be based only on:

- source popularity;
- number of articles;
- English-language availability;
- publisher size;
- social engagement;
- commercial search-engine rank.

Instead, ranking should combine configurable signals:

- direct relevance to the user’s scope;
- recency;
- source diversity;
- independent corroboration;
- primary-source status;
- geographic relevance;
- language coverage;
- novelty;
- evidence completeness;
- source reliability history;
- uncertainty and contradiction;
- user-defined priorities.

All ranking weights must be inspectable and editable.

## Recommended core architecture

```
User intent
  -> multilingual query expansion
  -> global source discovery
  -> source candidate review
  -> connector selection
  -> collection
  -> normalization
  -> language and region detection
  -> deduplication and clustering
  -> evidence and provenance records
  -> entities, claims, events and relationships
  -> workspace views, alerts, maps, timelines and exports
```

The central object is an observation, not an article.

### Observation

An observation can be:

- an article;
- a feed entry;
- a webpage snapshot;
- a video;
- an audio recording;
- a transcript segment;
- an image;
- an OCR region;
- a PDF page;
- a spreadsheet row;
- a repository event;
- an API record;
- a geospatial event;
- a user note;
- a local file;
- a live-stream metadata update.

Every observation must retain:

- original source;
- canonical URL or local reference;
- raw metadata;
- collection time;
- publication or event time;
- language;
- geographic scope;
- content hash;
- extraction method;
- transformation history;
- access and license notes;
- related observations;
- confidence and uncertainty.

## 1. Search and indexing

### Integrate now

Use SQLite FTS5 as the default local search layer.

SQLite FTS5 provides full-text indexing, tokenizers, prefix search, ranking hooks, and a small deployment footprint. It fits Synoptic’s SQLite-first design and avoids making Elasticsearch or OpenSearch mandatory.

Index:

- titles;
- summaries;
- extracted webpage text;
- transcripts;
- OCR text;
- document text;
- entity names;
- aliases;
- source names;
- locations;
- tags;
- user notes;
- claims and evidence descriptions.

Search must support:

- exact phrases;
- Boolean operators;
- prefix search;
- source filters;
- language filters;
- country/territory filters;
- date ranges;
- source type;
- workspace;
- entity;
- event;
- evidence status;
- saved searches.

### Optional later

OpenSearch or Meilisearch may become optional external search backends for installations with millions of observations. They must not be required by the default deployment.

### Do not add now

Do not add Elasticsearch, OpenSearch, Kafka, or a distributed vector database to the default stack. They increase memory, deployment complexity, and failure modes before Synoptic has the data model that would justify them.

## 2. Global web and research discovery

### SearXNG connector

SearXNG is a useful optional search connector because it is self-hostable, supports many search services, does not require user profiling, and exposes an HTTP search API with JSON/RSS output when enabled.

Use it for:

- multilingual web discovery;
- user-triggered research searches;
- source candidate generation;
- region- and language-specific searches;
- fallback discovery when an API is unavailable.

Do not depend on a public SearXNG instance. The user should be able to configure a self-hosted instance, a trusted remote instance, or disable it.

### GDELT connector

GDELT is valuable as one global discovery and event-context connector. Its data includes multilingual news coverage, event data, geographic data, and near-real-time APIs.

Use GDELT for:

- global event discovery;
- cross-language coverage comparison;
- article and document candidate discovery;
- geographic mention context;
- identifying coverage gaps;
- initial World Now signals.

Do not treat GDELT as the authoritative truth or as the only news source. It is an index and analysis source with its own extraction and coverage biases.

### Common Crawl connector

Common Crawl provides free web-crawl indexes and archived captures.

Use it for:

- historical page recovery;
- source-change comparison;
- locating older versions of public pages;
- research into removed or changed public material;
- URL existence and capture history.

Use it on demand, not as a continuous bulk crawler. Respect archive terms and source rights.

### Wikidata connector

Wikidata Query Service provides SPARQL queries and downloadable structured results.

Use it for:

- entity aliases;
- multilingual labels;
- country and territory relationships;
- organisation and person identifiers;
- geographic hierarchies;
- disambiguation;
- linking observations to stable entity IDs.

Wikidata should enrich observations, not decide what is true.

## 3. Multilingual processing

### Required baseline

Language and script detection must occur before ranking and summarization.

Store:

- original language;
- detected language confidence;
- script;
- translated text, if generated;
- translation model or provider;
- translation confidence;
- original text reference.

Search should query original text and translated text separately.

### Free-first translation architecture

Use a provider interface with:

- local translation models as optional workers;
- user-provided translation APIs;
- remote provider keys;
- no-translation fallback.

Translation must never overwrite original text. The user must be able to compare original and translated passages.

### Query expansion

For a user query, Synoptic should generate variants using:

- known aliases;
- transliteration;
- native scripts;
- country names and local place names;
- historic names;
- abbreviations;
- spelling variants;
- user-approved translations.

The user must be able to inspect and remove generated terms.

### Ranking warning

Translated duplicates must not count as independent corroboration. The system needs a source-lineage graph so ten translations or syndicated copies do not appear to be ten independent sources.

## 4. Documents and file extraction

### Apache Tika connector

Apache Tika is a strong optional document-extraction worker because it detects and extracts text and metadata from many file formats through a common interface.

Use it for:

- PDF;
- Word and OpenDocument documents;
- spreadsheets;
- presentations;
- archives;
- email-like files;
- embedded metadata;
- MIME detection.

Run Tika in a separate process or optional container with explicit size, time, recursion, and memory limits. Do not expose an unrestricted Tika server.

### Core document model

Store:

- original file hash;
- MIME type;
- file metadata;
- extracted text;
- page/slide/sheet coordinates;
- extraction errors;
- OCR status;
- source and license;
- derivative references.

## 5. Video and audio

### yt-dlp metadata connector

Use yt-dlp as an optional metadata and permitted-media connector. It supports many public video/audio sites and exposes titles, channels, dates, descriptions, chapters, subtitles, and source URLs.

Default behavior:

- metadata first;
- captions where permitted;
- original-source links;
- no automatic downloading;
- no DRM bypass;
- no credential harvesting;
- user-controlled local download only.

The connector should expose a clear “metadata only,” “captions,” and “download local copy” mode.

### whisper.cpp worker

Use whisper.cpp as an optional local transcription worker because it supports CPU-only inference, quantization, VAD, and multiple platforms.

Use it for:

- user-provided media;
- permitted local downloads;
- live audio that the user is authorized to process;
- timestamped transcript segments.

Transcripts must link back to exact time ranges. Transcription is an interpretation and must not be treated as verbatim certainty.

### FFmpeg worker

FFmpeg should be an optional worker for:

- converting user-provided media;
- extracting audio;
- generating low-bandwidth previews;
- segmenting local recordings;
- normalizing formats.

It should not be required for the basic dashboard.

## 6. OCR and image analysis

### Tesseract connector

Tesseract is an appropriate free/local OCR option for images and scanned documents. Use it as an optional worker with language packs selected by the workspace.

Store:

- OCR text;
- language and model;
- confidence;
- bounding boxes;
- source image hash;
- page or region;
- preprocessing steps.

OCR results must be displayed as extracted text, not silently merged into source text.

### Image metadata

Implement deterministic image handling before AI vision:

- EXIF metadata;
- perceptual hash;
- dimensions;
- MIME detection;
- duplicate detection;
- reverse-reference links;
- optional thumbnails;
- user-controlled stripping of metadata for exports.

## 7. Entity and relationship intelligence

### Use a general graph model

Synoptic needs entities and relationships for all fields, not just cybersecurity.

Entities can include:

- people;
- organisations;
- companies;
- projects;
- products;
- software;
- places;
- countries and territories;
- events;
- incidents;
- laws;
- standards;
- vessels;
- aircraft;
- datasets;
- claims;
- media objects.

Relationships must have:

- subject;
- predicate;
- object;
- source evidence;
- observed time;
- confidence;
- creator;
- status;
- contradiction links.

### STIX/MISP/OpenCTI compatibility

Do not install OpenCTI or MISP as required Synoptic services. They are large systems with domain-specific models and deployment costs.

Instead, implement optional import/export adapters for:

- STIX 2.1 bundles;
- TAXII collections;
- MISP events and objects;
- OpenCTI feeds where configured.

Borrow from OpenCTI:

- graph relationships;
- structured entities;
- investigation views;
- labels and taxonomies;
- exportable investigations.

Borrow from MISP:

- signed and shareable intelligence;
- warning lists;
- taxonomies;
- granular sharing controls;
- API-driven workflows.

Use these as interoperability formats, not as Synoptic’s complete product model.

## 8. OSINT and investigation capabilities

### Integrate as controlled connectors

Synoptic should support research connectors for:

- DNS and certificate transparency;
- domain and IP metadata;
- public repository activity;
- public corporate registries;
- sanctions and public watchlists;
- public datasets;
- archive captures;
- image and document analysis;
- public social and federated sources;
- geospatial data;
- public event feeds.

Each connector must declare:

- required credentials;
- domains contacted;
- data collected;
- rate limits;
- whether it is passive or active;
- legal and usage limitations;
- output schema;
- resource cost.

### SpiderFoot and Aleph lessons

SpiderFoot demonstrates modular OSINT collection, correlation rules, CLI/API operation, and SQLite-backed results.

Aleph demonstrates document and entity search, dataset containers, secure upload workflows, relationship graphs, timelines, and cross-dataset comparisons.

Synoptic should borrow those product ideas, not embed either platform as a dependency.

### Do not add

Do not add active scanning, exploitation, credential attacks, or intrusive collection. Synoptic is a public-source research and awareness platform. Connectors must remain passive unless a user explicitly configures an authorized external data source.

## 9. Geospatial intelligence

### MapLibre

Use MapLibre for the map UI because it is open source, cross-platform, and can render vector or raster tiles.

The map layer must support:

- markers;
- tracks;
- polygons;
- uncertainty circles;
- time sliders;
- source filters;
- country and language overlays;
- offline tile packages;
- attribution;
- low-bandwidth rendering.

### OpenStreetMap

Use OpenStreetMap data with proper attribution and license handling.

Use Nominatim for low-volume, user-triggered geocoding only, with caching and a switchable provider. Do not send periodic or bulk requests to the public Nominatim service.

Use Overpass for targeted read-only queries. For larger areas or repeated use, allow a self-hosted or downloadable regional dataset.

### GeoJSON

Make GeoJSON the interchange format for public geospatial observations and map layers.

### Public geographic connectors

Add optional connectors for:

- GDACS disaster alerts;
- USGS earthquake feeds;
- NASA FIRMS fire detections;
- ReliefWeb reports and disaster records;
- weather and severe-weather providers;
- user-provided KML, GeoJSON, GPX, CSV, and shapefiles converted locally.

These are global situational-awareness inputs, not military targeting data.

## 10. Global public-data connectors

The first connector pack should be international and balanced:

| Connector | Purpose | Key requirement | Default |
| --- | --- | --- | --- |
| GDELT | Global news/event discovery | None for basic APIs | Enabled as optional source |
| SearXNG | Multilingual web discovery | Configured instance | Optional |
| Wikidata | Multilingual entities and aliases | None | Optional |
| Common Crawl | Historical public-page recovery | None | On demand |
| GDACS | Global disaster alerts | None | Optional |
| USGS | Global earthquake data | None | Optional |
| NASA FIRMS | Satellite fire detections | Free MAP_KEY | Optional |
| ReliefWeb | Humanitarian reports/disasters | Approved appname | Optional |
| OSM/Overpass | Global geographic context | Rate limits/self-hosting | Optional |
| Open-Meteo or national weather feeds | Weather and forecasts | Provider-specific | Optional |
| Public government feeds | Country-specific official data | Varies | User/workspace selected |
| Public broadcasters and local media | Regional coverage | Source-specific | User-discovered |

No connector should be called “the global truth.” Each must expose its country, language, scope, limitations, and data provenance.

## 11. Scheduling and collection

### APScheduler

Use a persistent scheduler for:

- interval collection;
- cron schedules;
- one-time research jobs;
- WebSub renewals;
- archive checks;
- alert evaluation;
- report generation;
- cleanup and retention.

The scheduler must store jobs in SQLite by default, use explicit stable IDs, survive restarts, and handle missed runs with configurable misfire policy.

### Collection policy

Every source gets:

- schedule;
- timeout;
- concurrency limit;
- rate limit;
- retry count;
- exponential backoff;
- conditional request state;
- last success;
- last failure;
- next attempt;
- bytes and latency;
- parser version;
- health status.

Manual “Run update” may override backoff once, but it must show that it did so.

## 12. Alerts and notifications

### Core

Implement in-app alerts first:

- new matching observation;
- source failure;
- contradiction;
- geographic event;
- keyword/entity match;
- threshold change;
- scheduled digest;
- collection gap.

### Web Push

The PWA can use the browser Push API for opt-in notifications. Subscriptions are sensitive capability URLs and require CSRF protection and secure storage.

### ntfy

ntfy is the preferred optional notification connector because it can be self-hosted, supports simple HTTP publishing, works with limited connectivity, and can deliver to mobile clients.

### Matrix

Matrix is a useful optional collaboration and secure notification connector. It supports client-server synchronization, access tokens, and optional end-to-end encryption.

Do not require Matrix for the core application.

## 13. Authentication, secrets, and encryption

### Single-user default

A local single-user installation should work without an external identity provider.

It still needs:

- local account or installation password;
- secure session cookies;
- CSRF protection for state changes;
- rate limits on login and upload;
- role separation if multiple users are enabled;
- secure file permissions;
- audit events.

### Optional multi-user

Add OIDC support later for installations that need accounts, teams, or institutional deployment. Do not make an external identity provider mandatory.

### API keys

Never store raw API keys in ordinary source configuration records.

Use:

- environment variables for simple deployments;
- encrypted local secret storage for the single-user mode;
- OpenBao integration as an optional advanced secret backend;
- redacted logs;
- key rotation and delete controls.

OpenBao is suitable for installations needing centralized, auditable, identity-based secret management. It should not be part of the default stack.

### Sensitive exports

Use age-compatible encryption for:

- whistleblowing submissions;
- encrypted research bundles;
- API-key exports;
- private workspace backups;
- secure handoff packages.

Encryption keys must not be stored beside the encrypted bundle.

## 14. Offline and field operation

### Required

The frontend must provide:

- service-worker caching;
- cached workspace shell;
- cached recent observations;
- offline search over the local cache;
- queued notes and source edits;
- replay after reconnect;
- sync cursors;
- conflict detection;
- low-bandwidth automatic adaptation;
- manual export of a field briefing.

### Local storage

Use IndexedDB for browser-side cache and queues. Keep SQLite as the authoritative server-side store.

### Synchronization model

Use:

- workspace ID;
- client ID;
- monotonic cursor;
- changed-since API;
- idempotency keys;
- last-write or explicit conflict handling;
- upload queue;
- retry state;
- local audit trail.

## 15. Access resilience

Implement a connector abstraction for:

- user-owned HTTP proxy;
- Tor SOCKS proxy;
- remote collector;
- alternate source mirror;
- cached archive;
- local file import;
- delayed upload;
- store-and-forward bundles.

The platform may help users reach lawful public data through configured routes. It must not bypass authentication, DRM, paywalls, access controls, or source restrictions.

The UI must report:

- direct route failed;
- proxy route succeeded;
- archive used;
- content is stale;
- source unavailable;
- source blocked or rate-limited.

## 16. Live sources

Live source support should be metadata-and-link based by default:

- official HLS/DASH/embed URL;
- stream title and provider;
- start time;
- current status;
- language;
- transcript availability;
- authorized player link.

Use hls.js or the native browser player only where the provider permits it. Do not restream third-party content or bypass DRM.

Live inputs should be normalized into observations:

- stream started;
- stream ended;
- title changed;
- description changed;
- transcript segment available;
- source unavailable.

## 17. Whistleblowing and sensitive submissions

This must be a separate security boundary, not a feature bolted into ordinary source ingestion.

Required design:

- separate submission route and storage;
- encryption before persistence where possible;
- minimal metadata;
- no analytics;
- no third-party media;
- strict file-size/type limits;
- malware scanning in isolation;
- submission receipt and follow-up token;
- safe journalist/admin workflow;
- audit trail without revealing submission contents;
- secure deletion and retention policies.

SecureDrop and GlobaLeaks are references for workflow and threat modelling. Synoptic should not claim to replace them until the secure submission path has been independently audited.

## 18. Resource assessment

Automatic assessment should drive:

- polling frequency;
- media loading;
- transcription availability;
- OCR worker activation;
- map detail;
- result size;
- cache strategy;
- sync batch size;
- concurrent connectors.

Assessment inputs:

- CPU and memory;
- browser capabilities;
- storage;
- connection type;
- latency;
- bandwidth;
- online/offline state;
- server capacity;
- worker availability.

No heavy service should be silently activated on a low-resource device.

## 19. What belongs in the default deployment

Default:

- FastAPI backend;
- Preact frontend;
- SQLite;
- SQLite FTS5;
- source/observation/evidence tables;
- scheduler;
- RSS/Atom, webpage, JSON, sitemap, local-file connectors;
- source discovery;
- global metadata and language fields;
- OPML import/export;
- basic maps with configurable tiles;
- in-app alerts;
- PWA cache;
- backups and exports;
- CLI administration.

Optional profiles:

- SearXNG;
- GDELT;
- Common Crawl;
- Tika;
- Tesseract;
- whisper.cpp;
- FFmpeg;
- MapLibre tile server;
- ntfy;
- Matrix;
- OpenBao;
- OpenSearch;
- Postgres;
- object storage;
- local translation;
- local embeddings;
- STIX/TAXII/MISP/OpenCTI adapters.

## 20. What must not become mandatory

Do not make these mandatory:

- paid APIs;
- a cloud account;
- an external database;
- a vector database;
- an LLM;
- a translation API;
- a single search engine;
- a single news provider;
- US or European sources;
- English;
- SearXNG;
- OpenCTI;
- MISP;
- Aleph;
- SpiderFoot;
- Tika;
- FFmpeg;
- a GPU;
- a dedicated map server;
- a third-party notification service.

## 21. Recommended implementation order

### Batch 1 — Global data foundation

- Add source country, territory, language, script, region, source category, and coverage fields.
- Add observation language and geographic scope.
- Fix source lineage and syndicated-copy detection.
- Add SQLite FTS5.
- Add search API with language, region, source, and date filters.
- Add provenance records inspired by W3C PROV-DM.
- Add source-diversity metrics.

### Batch 2 — Discovery and global coverage

- Add multilingual query expansion.
- Add source candidate discovery.
- Add SearXNG connector.
- Add GDELT connector.
- Add Wikidata entity enrichment.
- Add Common Crawl historical lookup.
- Add transparent query and ranking explanations.

### Batch 3 — Scheduler and reliability

- Add persistent scheduling.
- Add retries and exponential backoff.
- Add collection locks.
- Add source health history.
- Add job inspection and manual retry.
- Add cleanup and retention policies.

### Batch 4 — Documents and media

- Add local file ingestion.
- Add Tika worker.
- Add Tesseract worker.
- Add yt-dlp metadata connector.
- Add whisper.cpp worker.
- Add FFmpeg worker for local/permitted media.
- Add timestamped transcript and OCR evidence.

### Batch 5 — Maps and public data

- Add MapLibre view.
- Add GeoJSON layer model.
- Add OSM geocoding with provider abstraction and cache.
- Add GDACS, USGS, NASA FIRMS, ReliefWeb and weather connectors.
- Add country/language coverage map.
- Add offline field map export.

### Batch 6 — Alerts and collaboration

- Add alert rules.
- Add in-app alert queue.
- Add Web Push.
- Add ntfy connector.
- Add optional Matrix connector.
- Add scheduled briefings and exports.

### Batch 7 — Identity and sensitive workflows

- Add local authentication.
- Add role model.
- Add encrypted secret storage.
- Add optional OpenBao backend.
- Add age-encrypted bundles.
- Build the separate whistleblowing subsystem only after threat modelling and security review.

### Batch 8 — Interoperability and scale

- Add STIX 2.1/TAXII import/export.
- Add MISP adapter.
- Add OpenCTI adapter.
- Add optional Postgres and OpenSearch profiles.
- Add object-storage profile.
- Add connector SDK and permission manifest.
- Add complete deployment qualification.


## 20. Deterministic research, evidence, and constrained-model architecture

Synoptic must treat deterministic research as the primary product path. ALICE/AIML, RiveScript, ChatScript, ELIZA, and finite-state dialogue systems are reference patterns for the rule and conversation layer, not replacements for Synoptic's evidence platform.

The research pipeline is:

```text
source
  -> raw observation
  -> normalized item
  -> item version
  -> evidence fragments
  -> deterministic entities, locations, dates, and numbers
  -> claims, clusters, relationships, and timelines
  -> research questions and reports
```

The current `items` table is a searchable derived record. The completed model must also preserve:

- raw observations;
- item versions;
- exact evidence fragments;
- source and copy lineage;
- claims;
- entities and locations;
- relationships;
- timeline events;
- research projects and questions;
- hypotheses;
- annotations;
- contradictions;
- reports and exports.

Every evidence-backed result must retain its source URL or local reference, publication and collection timestamps, exact text/table/page/slide/timestamp/image-region location where available, transformations applied, and whether it is directly observed, deterministically extracted, model-generated, user-entered, or unresolved.

### Deterministic conversation and command layer

Extend the rule/matching service into a deterministic command layer supporting:

- exact commands and aliases;
- keyword and concept groups;
- wildcards and regular expressions;
- topics, entities, locations, and date ranges;
- source, language, modality, and workspace filters;
- finite-state multi-step research workflows;
- session variables;
- explicit fallbacks;
- explainable rule matches.

Examples include:

- “Compare renewable energy in France and India.”
- “Show what changed in this workspace this week.”
- “Save this item as evidence for question three.”
- “Find contradictory claims about this company.”

The deterministic layer must execute basic commands without a model.

### Constrained small-model layer

AI remains optional. When enabled, a small local model may receive only a bounded evidence packet containing a user question, selected evidence, source metadata, calculated values, and known conflicts.

Permitted model tasks:

- structured field extraction;
- evidence classification;
- claim grouping;
- contradiction explanation;
- answering a question from supplied evidence;
- short cited synthesis;
- identifying unanswered questions.

The model must return structured output containing supporting evidence IDs, contradictory evidence IDs, uncertainty, inference status, and unanswered questions. It must not browse unrestricted material, invent sources, replace original evidence, silently discard contradictions, or make Synoptic unusable when disabled.

The deterministic path must provide search, filtering, comparison, aggregation, timelines, tables, evidence inspection, and exports without model inference.

### Global and multilingual coverage

Research must not be dominated by English-language or single-country sources. Source and observation records must track country, region, language, script, publisher type, source ownership, primary/secondary status, original/translated status, timezone, and geographic scope.

Synoptic must expose coverage gaps and source-lineage duplication. Translations and syndicated copies must not count as independent corroboration. Users must be able to inspect original and translated evidence side by side.

## 21. Voice command and spoken research mode

Synoptic should provide a voice interface for issuing commands and asking research questions.

Voice mode must have three levels:

1. **Push-to-talk command mode** — default, privacy-preserving, and usable with no always-on listener.
2. **Voice research mode** — transcribes a spoken research question, runs the same deterministic query pipeline as text, and reads or displays the cited result.
3. **Optional hands-free mode** — user-enabled only, with an explicit microphone indicator, pause control, local processing preference, and immediate disable control.

Speech input must be provider-neutral:

- browser or operating-system speech recognition when available;
- optional local `whisper.cpp` or equivalent worker;
- optional user-configured remote speech-to-text provider;
- typed-input fallback when speech is unavailable.

The transcript must be preserved as an input record and linked to the resulting command, query, evidence packet, and report. Original audio must be retained only when the user explicitly enables recording.

Voice commands must pass through the same deterministic rule engine as typed commands. They must support:

- create or select a workspace;
- add or discover a source;
- start ingestion;
- search and filter evidence;
- compare entities, countries, dates, or sources;
- save and annotate evidence;
- create research questions;
- build timelines;
- identify contradictions;
- generate or export a cited report;
- read the current result aloud.

Actions that delete data, publish material, transmit private content, change credentials, or trigger external side effects require explicit confirmation. Voice recognition errors must never silently perform destructive or sensitive actions.

Speech output is optional and must be provider-neutral:

- browser/system text-to-speech;
- optional local Piper or equivalent voice;
- optional user-configured remote provider;
- visible text and citations always remain available.

Voice mode must work without an LLM. Spoken commands are transcribed, normalized, matched, validated, and executed deterministically. A small model may be used only for bounded research synthesis after evidence selection.

Required voice audit data includes:

- transcript;
- recognized language;
- recognition provider;
- confidence where available;
- interpreted command;
- confirmation state;
- execution result;
- cited evidence;
- whether audio was stored or discarded.


## Final recommendation

Synoptic should become a global observation platform with a small local core and optional capability packs.

The core should be:

- multilingual-aware;
- source-diverse;
- evidence-preserving;
- searchable;
- offline-capable;
- geographically aware;
- free-first;
- inspectable;
- deployable on weak hardware.

The optional packs should add search engines, public-data providers, media processing, translation, maps, notifications, secret management, and interoperability without making any provider or country the default worldview.

The most important next technical work is not another feed connector. It is the global data foundation:

1. observation and provenance schema;
2. language/region/source metadata;
3. SQLite FTS5 search;
4. source lineage and deduplication;
5. transparent source-diversity and coverage metrics;
6. multilingual discovery.

Without that foundation, adding more providers only creates a larger, more opaque dashboard.


## God’s Eye View architectural findings integrated

The full God’s Eye View audit is now captured in [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).

The integration expands Synoptic’s plan in these areas:

1. registered source manifests and normalized provider snapshots;
2. typed deterministic tools with query/action separation;
3. workflow/run/artifact lifecycle management;
4. evidence, claims, entities, locations, contradictions, and provenance;
5. geospatial translation from unstructured material to verified spatial waypoints;
6. deterministic routing and reachability through OSRM/Valhalla-style adapters;
7. transport-neutral voice command sessions;
8. MCP as a canonical catalog adapter;
9. constrained evidence packets for optional small-model synthesis;
10. source licensing, privacy, security, provider budgets, and kill switches;
11. resource adaptation for local hardware;
12. layered deterministic and security testing.

These are architectural patterns, not a requirement to copy God’s Eye View’s Cesium renderer, datasets, visual identity, cloud realtime voice, or provider-specific code.


## War Monitor and strongest alternatives audit

This section records the implementation-level findings from auditing War Monitor, World Monitor, Seldon Vault, and Mappit. The objective is selective architectural borrowing. Synoptic must remain usable with inference disabled.

### Product separation

| Product | Deterministic value | Model-dependent value | Synoptic decision |
| --- | --- | --- | --- |
| War Monitor | Source ingestion, event records, geocoding, category/status fields, source links, timelines, spatial layers, alerts, dossiers | Event classification, severity scoring, summaries, conflict threading, predictions, voice analyst | Borrow the event/evidence/verification/timeline/geospatial structure. Keep classification and summaries optional. Never let a model create unsupported facts or severity. |
| World Monitor | Source registry, independent refreshes, REST/MCP/CLI/SDK surfaces, cached snapshots, health states, source attribution, country risk and infrastructure datasets | AI briefs, travel-risk drafts, enrichment and some scored indices | Borrow source manifests, provider health, structured API/MCP, cache tiers, attribution, and explicit source-dependent outputs. Treat scored indices as derived signals, not truth. |
| World Monitor GDELT mode | GDELT ingestion, geocoded event grouping, time windows, source-specific merging, raw event research | AI pattern interpretation and summaries | Borrow GDELT as one connector only. Preserve raw GDELT lineage and mark its media-derived signals as unverified until independently corroborated. |
| Seldon Vault | Public source collection, forecast archive, publication timestamps, source ratings, outcome records, Brier-score evaluation, source audit history | Multi-agent forecasts, Bayesian updates, skeptic/arbitration, causal narratives, long-horizon scenarios | Borrow forecast schemas, immutable publication snapshots, outcome evaluation, calibration metrics, and audit history. Keep forecasting outside the inference-free core and label it as optional analysis. |
| Mappit | User-created pins, collections, overlays, imported datasets, comments, moderation, map sharing, spatial extent, private/public controls | Any assistant answers or AI-assisted map interpretation | Borrow collaborative map artifacts, explicit visibility, moderation, import/export, and geospatial provenance. Do not copy its hosted privacy model into Synoptic without workspace authorization and retention controls. |

### Deterministic core requirements

Synoptic must implement these without an LLM:

1. registered source connectors with source-specific coverage, licence, retention, rate, and privacy policies;
2. raw observations and immutable observation versions;
3. event records with source links, timestamps, locations, categories, and verification state;
4. source-lineage graphs so syndicated copies and translations do not count as independent corroboration;
5. evidence fragments with exact URL, document position, timestamp, page, image region, or transcript interval;
6. configurable corroboration rules;
7. timelines and replay from stored observations;
8. geocoding with ambiguity and confidence preserved;
9. GeoJSON map artifacts and user-created annotations;
10. alerts and geofences based on deterministic predicates;
11. source health, freshness, partial-result, fallback, and failure states;
12. REST, CLI, and MCP access to the same canonical tools;
13. reproducible exports containing source, licence, retrieval time, transformation history, and uncertainty.

### Model boundary

Models may be enabled only after deterministic collection and evidence selection. A model may:

- classify a bounded evidence packet;
- propose event categories or entity links;
- draft a short cited summary;
- propose a research question;
- generate a forecast as a clearly labelled hypothesis;
- translate or normalize text when the original is retained.

A model may not:

- silently fetch unrestricted sources;
- replace raw evidence;
- turn repeated reporting into corroboration;
- assign authoritative severity;
- modify source records;
- publish, alert, delete, or export without deterministic policy checks;
- produce a route or safety conclusion without the routing and evidence engines;
- make Synoptic unusable when the model is disabled.

### Security and privacy controls

Adopt the following controls:

- fixed provider registry; never accept arbitrary upstream URLs;
- per-provider HTTPS, redirect, MIME, size, timeout, concurrency, and cache policy;
- server-only storage for credentials;
- authenticated workspace APIs for non-local deployments;
- explicit authorization interceptors on every tool and nested tool call;
- audit records for source access, exports, alerts, MCP calls, voice commands, and confirmations;
- consent and disclosure before external media, geocoding, routing, notifications, or cloud speech;
- approximate-location minimization for geofences and alerts;
- no default retention of raw voice audio;
- redaction of sensitive coordinates and personal data in exports;
- CSRF/origin protection and rate limits;
- provider kill switches and spend limits;
- source-specific data-subject removal/correction workflow;
- separate security boundary for sensitive submissions.

Same-site checks, an MCP key, or a public read-only endpoint are not authentication. Source failures must never be hidden by silently substituting another source.

### Licensing and data governance

Every connector and imported dataset needs a machine-readable licence record:

- provider and endpoint;
- licence/terms URL and review date;
- attribution text;
- raw-data redistribution status;
- derivative-data status;
- cache and retention limits;
- commercial-use restrictions;
- API-key requirements;
- privacy/contact restrictions;
- takedown/correction process;
- source kill switch.

Specific cautions:

- War Monitor's site descriptions do not establish that its implementation or datasets are reusable.
- World Monitor source code is AGPL-3.0-only; code reuse creates copyleft obligations. Its data sources retain their own provider terms, and the project distinguishes self-hosted credentials from hosted data access.
- GDELT is an open research data source, but Synoptic must preserve its own attribution and usage conditions and must not present GDELT-derived media signals as ground truth.
- Seldon Vault is described as proprietary; use its public API only under its terms and do not copy implementation or forecasts as if they were open source.
- Mappit content, user submissions, map layers, and API responses require separate terms review; hosted availability does not grant redistribution rights.
- Liveuamap may be used as a research reference or licensed connector only after its API/content terms are accepted; third-party social content remains governed by its original source terms.

### Geospatial integration

Borrow the following patterns:

- event-to-location extraction with explicit resolution status;
- point, line, polygon, corridor, and uncertainty geometry;
- source-backed coordinates and geocoder provenance;
- independent location mentions and conflict detection;
- time-valid geometry;
- deterministic GeoJSON artifacts;
- replayable timelines;
- geofences and alert predicates;
- OSRM/Valhalla-style routing behind a provider interface;
- reachability and affected-area analysis;
- map layers for sources, events, claims, and uncertainty.

A geocoded point is not a verified event. A route is not a safety conclusion. Synoptic must carry uncertainty and source coverage into every spatial result.

### Voice integration

Borrow the product pattern of a voice intelligence briefing, but implement it as a deterministic command surface first:

- push-to-talk;
- visible transcript;
- language and recognition-provider metadata;
- command grammar and aliases;
- explicit command preview;
- same tool catalog as text, API, and MCP;
- cancellation and stale-session protection;
- confirmation for exports, notifications, external requests, credential changes, and destructive operations;
- optional local whisper.cpp or browser/system speech recognition;
- optional text-to-speech;
- no default audio retention.

A spoken command must be stored as an input event linked to its normalized command, tool run, evidence, and output. Voice must work when all LLM features are disabled.

### MCP integration

Implement MCP as a thin adapter around Synoptic's canonical catalog. Expose:

- source health and coverage;
- observation search;
- evidence lookup;
- entity/location/timeline queries;
- provenance tracing;
- research workflow status;
- report export with permission checks;
- map artifact retrieval.

Use loopback-only MCP by default for local installs. Remote MCP requires authentication, workspace authorization, rate limits, audit logging, request-size limits, cancellation on disconnect, and explicit data-export permissions. Do not expose private evidence through a public read-only MCP endpoint.

### Resource and deployment profile

Default Synoptic must remain lightweight:

- FastAPI, Preact, SQLite, FTS5, scheduler, and deterministic connectors;
- lazy source activation;
- bounded queues and per-provider budgets;
- incremental ingestion;
- cache tiers with explicit freshness;
- low-bandwidth and offline modes;
- optional MapLibre/GeoJSON map layer;
- optional workers for OCR, transcription, translation, and routing.

Do not make Cesium, Redis, Postgres, OpenSearch, cloud speech, a GPU, an LLM, ACLED credentials, or a single commercial API mandatory. Add external services only as capability packs.

### Required roadmap work

1. Add source_manifests, source_lineage, observation_versions, evidence_fragments, event_records, verification_states, and forecast_records tables.
2. Add deterministic event categorization, severity rules, corroboration rules, timeline replay, geofence predicates, and correction workflows.
3. Add source-specific health/freshness/fallback envelopes and provider budgets.
4. Add canonical tool catalog with REST, CLI, voice, internal workflow, and MCP surfaces.
5. Add a research-run ledger preserving every source success, failure, fallback, transformation, and output artifact.
6. Add geospatial extraction, ambiguity handling, GeoJSON artifacts, OSRM/Valhalla adapters, and route/reachability uncertainty.
7. Add collaborative map artifacts with private/public workspace visibility and moderation.
8. Add optional forecast records with publication-time probability, horizon, methodology, source packet, outcome definition, resolution time, and Brier score; never mix forecasts with observed facts.
9. Add voice-session records and deterministic command execution.
10. Add security, privacy, licensing, resource, and negative-path tests for every connector and surface.


## AlternativeTo God’s Eye View alternatives: integrated findings

The complete audit of the six alternatives listed on the God’s Eye View AlternativeTo page is now part of the Synoptic roadmap:

- World Monitor: multi-domain source architecture, caching, APIs, MCP, alerts, and self-hosting;
- World Wide View: plugin manifests, permissions, typed event bus, and live geospatial streams;
- World Monitor GDELT: GDELT/media-signal aggregation, treated as technically ambiguous and not canonical World Monitor;
- War Monitor: event verification, source families, conflict threads, reconciliation, and alert thresholds;
- World News Pulse: lightweight GDELT snapshots, filters, rankings, tone, and direct source links;
- Mappit: durable place-time records, storylines, historical replay, map layers, user artifacts, and read-only MCP.

These findings are translated into deterministic Synoptic requirements: event/evidence records, source independence, verification transitions, historical replay, geospatial provenance, alert lifecycles, permissioned extensions, canonical API surfaces, and an optional isolated forecasting ledger. The detailed roadmap is [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).


## First-class forecasting requirement

The platform roadmap now treats forecasting as a core vertical after the evidence, event, source-independence, verification, and deterministic-indicator foundations.

Required forecasting capabilities include:

- incident, conflict, disruption, hazard, humanitarian, cyber, transport, and user-defined outcome forecasts;
- deterministic and optional model-assisted methods;
- forecast horizons and geographic scopes;
- evidence snapshots and counterevidence;
- probability history and update reasons;
- resolution criteria and outcomes;
- historical backtesting;
- Brier scoring and calibration;
- forecast reports, dashboards, API, MCP, alerts, and voice queries.

The detailed design is in the forecasting section of [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).


## Complete capability-inventory integration

The roadmap now treats Synoptic as five shared workflow modes—Follow, Research, Incident, Field, and Idea—over one evidence/provenance layer, with Forecasting as a first-class analytical vertical.

The integration also adds:

- full multimodal, repository, structured-data, social, live-stream, and local-file coverage;
- versioned observations and fine-grained evidence locators;
- source families, publisher relationships, event records, claims, contradictions, and reconciliation;
- offline field operations and humanitarian coordination;
- secure tip-line isolation;
- MISP/OpenCTI interoperability;
- route-aware geospatial analysis;
- deterministic alerts, historical replay, and forecast calibration;
- API, CLI, MCP, voice, and deployment parity;
- explicit boundaries against tactical targeting, intrusion, covert surveillance, and speculation-as-fact.

See [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md) for the complete scope and build order.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

## Sequence status

Any phases, batches, implementation orders, or rollout sequences written in this supporting document are historical or subject-specific source material. The only active implementation sequence is in [ROADMAP.md](ROADMAP.md).

End source copy.


### PROFILE_ROADMAP.md

Original source copy, synchronized from main:

# Synoptic Operational Profile Roadmap

Synoptic will support a large library of configurable operational profiles.

Profiles are templates, not separate products. Each profile can define:

- dashboard layout;
- source packs;
- terminology;
- alert types;
- map layers;
- workflows;
- permissions;
- report formats;
- retention policies;
- integrations;
- default filters;
- accessibility settings.

Users can select one profile, combine several profiles, or create a custom profile.

## Profile composition

A profile is made from reusable components:

- source pack;
- dashboard layout;
- workspace template;
- alert pack;
- map-layer pack;
- research workflow;
- report template;
- role and permission template;
- terminology pack;
- language pack;
- integration pack.

Example combinations:

- Humanitarian Convoy + Journalist + Conflict Researcher;
- Critical Infrastructure + Cybersecurity Intelligence + Emergency Management;
- Traveller + Family Safety + Local Community;
- Newsroom Editor + Fact Checker + Investigative Journalist;
- Disaster Response + Search and Rescue + Medical Response.

## Profile library

### Personal and community

- Personal Awareness — topics, local events, and global developments.
- Family Safety — emergency contacts, shelters, alerts, routes, and check-ins.
- Traveller — travel advisories, transport, border status, and hazards.
- Expatriate — home-country and host-country monitoring.
- Community Coordinator — local reports, needs, resources, and volunteers.
- Accessibility User — voice, captions, simplified layouts, and accessible alerts.
- Offline User — cached maps, delayed synchronisation, and low-bandwidth operation.

### Journalism and research

- Journalist — travel safety, sources, incidents, and evidence.
- Investigative Journalist — research projects, claims, documents, and timelines.
- Newsroom Editor — assignment management, verification, and publishing.
- OSINT Analyst — multi-source collection, entities, events, and provenance.
- Fact Checker — claims, contradictions, corrections, and source comparison.
- Academic Researcher — papers, datasets, citations, and research notes.
- Historical Researcher — archives, timelines, versions, and historical sources.
- Documentary Researcher — video, audio, images, interviews, and media evidence.
- Election Observer — public events, election information, incidents, and verification.
- Human Rights Monitor — public documentation, incidents, testimony, and evidence chains.
- Whistleblowing Recipient — secure submissions, source communication, and case review.

### Humanitarian and emergency response

- Humanitarian Organisation — aid delivery, needs, shelters, and affected populations.
- Humanitarian Convoy — movement safety, roads, hazards, check-ins, and services.
- Disaster Response Team — damage, warnings, maps, resources, and coordination.
- Search and Rescue — incident locations, access routes, weather, and team coordination.
- Emergency Management — common operating picture, alerts, resources, and agencies.
- Civil Protection — public warnings, evacuation, infrastructure, and local response.
- Medical Response — hospitals, clinics, supplies, access, and health incidents.
- Public Health Team — outbreaks, health advisories, capacity, and public information.
- Fire and Rescue — fire, smoke, weather, access routes, and affected infrastructure.
- Shelter Coordinator — capacity, supplies, arrivals, and service status.
- Volunteer Coordinator — volunteers, tasks, supplies, and local needs.
- Missing Persons Coordinator — public reports, case records, locations, and follow-up.

### Public safety and government

- Police Public Safety — public incidents, emergencies, road safety, and coordination.
- Emergency Communications — alerts, public messages, and information verification.
- Local Government — public services, infrastructure, events, and community reports.
- Border and Transport Authority — crossings, roads, ports, airports, and disruptions.
- Diplomatic Mission — regional risk, citizen support, travel status, and alerts.
- Consular Assistance — citizens abroad, crisis updates, and assistance coordination.
- Public Event Safety — crowds, transport, weather, incidents, and emergency services.
- Campus Safety — university incidents, alerts, facilities, and student support.
- Prison and Detention Oversight — public incidents, inspections, health, and accountability.

### Security and risk

- Defence Situational Awareness — strategic public-source conflict and regional monitoring.
- Conflict Researcher — actors, incidents, timelines, humanitarian impact, and sources.
- Corporate Security — travel, facilities, incidents, and regional risk.
- Executive Protection Support — public events, travel advisories, and infrastructure.
- Risk Intelligence Team — country, regional, political, and operational risk.
- Business Continuity — disruptions, suppliers, facilities, and recovery.
- Supply Chain Risk — ports, roads, borders, suppliers, weather, and incidents.
- Insurance and Catastrophe Analysis — public damage, disasters, claims context, and timelines.
- Critical Infrastructure Operator — power, water, telecoms, transport, and public disruptions.
- Cybersecurity Intelligence — public advisories, vulnerabilities, repositories, and threat reporting.

### Specialist information

- Energy and Utilities — supply, outages, markets, and infrastructure.
- Maritime Operations — ports, shipping, weather, incidents, and navigation notices.
- Aviation Operations — airports, airspace notices, weather, and disruptions.
- Climate and Environment — weather, climate, fires, floods, pollution, and ecosystems.
- Agriculture and Food Security — weather, crops, logistics, disease, and markets.
- Technology and AI — research, releases, companies, papers, and ecosystem changes.
- Open-Source Software — repositories, releases, issues, dependencies, and vulnerabilities.
- Financial and Market Research — companies, markets, filings, macro events, and analysis.
- Real Estate and Urban Planning — planning, construction, transport, zoning, and development.
- Education and Policy — research, legislation, institutions, and public debate.
- Arts, Culture, and Media — events, creators, releases, criticism, and trends.

## Roadmap phases

### Phase 1 — Profile framework

- define the profile schema;
- define profile composition;
- create profile metadata;
- create source-pack references;
- create dashboard-layout references;
- create alert-pack references;
- create map-layer references;
- create workflow references;
- create report-template references;
- support custom profiles;
- support profile combinations;
- support import and export.

### Phase 2 — Core profiles

Implement the first complete profiles:

- Personal Awareness;
- Traveller;
- Journalist;
- OSINT Analyst;
- Researcher;
- Humanitarian Organisation;
- Emergency Management;
- Conflict Researcher;
- Critical Infrastructure;
- Cybersecurity Intelligence.

Each profile must be functional end to end, not just a label.

### Phase 3 — Field and emergency profiles

- Humanitarian Convoy;
- Disaster Response Team;
- Search and Rescue;
- Civil Protection;
- Medical Response;
- Public Health Team;
- Fire and Rescue;
- Shelter Coordinator;
- Volunteer Coordinator;
- Missing Persons Coordinator;
- Community Coordinator;
- Offline User.

### Phase 4 — Journalism and public-interest profiles

- Investigative Journalist;
- Newsroom Editor;
- Fact Checker;
- Documentary Researcher;
- Historical Researcher;
- Election Observer;
- Human Rights Monitor;
- Whistleblowing Recipient;
- Emergency Communications.

### Phase 5 — Government and public-safety profiles

- Police Public Safety;
- Local Government;
- Border and Transport Authority;
- Diplomatic Mission;
- Consular Assistance;
- Public Event Safety;
- Campus Safety;
- Prison and Detention Oversight.

These profiles should focus on public information, emergency coordination, accountability, and evidence management.

### Phase 6 — Business and infrastructure profiles

- Corporate Security;
- Executive Protection Support;
- Risk Intelligence Team;
- Business Continuity;
- Supply Chain Risk;
- Insurance and Catastrophe Analysis;
- Critical Infrastructure Operator;
- Energy and Utilities;
- Maritime Operations;
- Aviation Operations.

### Phase 7 — Specialist profiles

- Climate and Environment;
- Agriculture and Food Security;
- Technology and AI;
- Open-Source Software;
- Financial and Market Research;
- Real Estate and Urban Planning;
- Education and Policy;
- Arts, Culture, and Media.

### Phase 8 — Profile marketplace and community packs

- publish profile packs;
- publish source packs;
- publish dashboard layouts;
- publish alert packs;
- publish map-layer packs;
- publish report templates;
- version packs;
- sign packs;
- inspect permissions;
- display paid-provider requirements;
- allow ratings and reviews;
- support organisation-private packs;
- support community-maintained packs.

## Profile acceptance criteria

A profile is complete only when it has:

- a defined user and use case;
- relevant source defaults;
- relevant dashboard layout;
- relevant alerts;
- relevant map layers;
- relevant terminology;
- relevant workflows;
- relevant report templates;
- permissions and privacy settings;
- accessibility settings;
- documentation;
- test data;
- acceptance tests;
- import/export support;
- a clear list of limitations.

A profile must not be considered complete merely because it appears in a selector.

## User control

Users can:

- change profiles;
- combine profiles;
- create custom profiles;
- edit source packs;
- remove default sources;
- change alert rules;
- change dashboards;
- change map layers;
- change terminology;
- change language;
- disable automation;
- export the profile;
- share the profile;
- reset to defaults.

Profiles are starting points, not restrictions on what users may research.

## Profile roadmap completion

The profile roadmap is complete when Synoptic can support:

- general personal awareness;
- travel and family safety;
- journalism and research;
- OSINT and fact checking;
- humanitarian and disaster response;
- emergency management;
- public-safety coordination;
- infrastructure and business risk;
- specialist fields;
- secure whistleblowing;
- custom user-defined operating profiles;
- profile combinations;
- community and organisation profile packs.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

## Sequence status

Any phases, batches, implementation orders, or rollout sequences written in this supporting document are historical or subject-specific source material. The only active implementation sequence is in [ROADMAP.md](ROADMAP.md).

End source copy.


### README.md

Original source copy, synchronized from main:

# Synoptic

> **See what matters.**

Synoptic is a free-first, user-configurable information aggregation, monitoring, and research workspace.

It is designed for people who want to follow or investigate anything:

- a technical field;
- a scientific idea;
- a company or market;
- a software project;
- a local area;
- a public issue;
- an incident;
- a product;
- a person or organisation;
- a research question;
- a hobby;
- a personal project;
- or any combination of subjects.

Synoptic is not a fixed news dashboard, a conflict dashboard, or a single-purpose intelligence product. The user defines the subject, scope, sources, rules, dashboard, and workflow.

---

## What Synoptic does

Synoptic gathers information from sources selected by the user, normalises it, removes duplicates, detects relevant changes, preserves evidence, and makes the result searchable and understandable.

The platform is intended to help answer:

- What is new?
- What changed?
- What matters?
- Which sources are reporting it?
- Are sources corroborating or contradicting each other?
- What evidence supports this conclusion?
- What questions remain unanswered?
- What should I investigate next?

Synoptic combines continuous monitoring with deliberate research.

### Follow mode

Follow mode watches a subject over time.

Examples:

- follow a technology;
- follow a scientific field;
- follow a company and its competitors;
- follow a software project;
- follow a local development;
- follow an incident;
- follow a policy proposal;
- follow a person, organisation, product, or place;
- follow an idea as it spreads and changes.

### Research mode

Research mode is an active investigation workspace.

It helps users:

- define research questions;
- collect material;
- search across sources;
- save and annotate evidence;
- build timelines;
- map entities and relationships;
- compare sources;
- identify contradictions;
- track hypotheses;
- record unanswered questions;
- produce cited briefings and reports.

### Incident mode

Incident mode is a template for events that unfold over time. It can be used for security incidents, product failures, transport disruptions, natural events, legal or regulatory developments, public controversies, business crises, local events, or any user-defined incident.

### Field mode

Field mode is for broad, long-running areas such as cybersecurity, climate, robotics, energy, medicine, education, economics, public policy, software engineering, or any field the user defines.

### Idea mode

Idea mode follows the development of a concept, proposal, theory, technique, standard, argument, product idea, or cultural or political idea.

---

## Any source, any modality

Synoptic is not an RSS reader with extra buttons. RSS is only one connector.

The source system is designed to support any source that provides information over time or on demand.

### Text and web

- RSS and Atom;
- JSON feeds;
- websites and blogs;
- sitemaps;
- press-release pages;
- documentation;
- public forums;
- newsletters;
- email;
- user-pasted URLs;
- webpage change monitors.

### Video

- YouTube channels, playlists, and videos;
- Vimeo and other public video platforms;
- public video feeds;
- livestream metadata;
- recorded meetings and presentations;
- public archives;
- user-uploaded videos;
- local video folders;
- explicitly configured network streams.

Video processing can include metadata, captions, local speech-to-text, timestamped transcript segments, keyframe extraction, OCR, scene detection, entity extraction, and links to evidence at the relevant timestamp.

Synoptic does not need to download and redistribute every video. It can work with public metadata, permitted captions, local files, user-provided material, and timestamped links to the original source.

### Audio

- podcasts;
- radio and public audio feeds;
- recorded meetings;
- local audio files;
- public livestream audio;
- YouTube audio;
- user-provided recordings.

Audio can be transcribed, segmented by timestamp, indexed, searched, and linked back to the original recording.

### Images

- image pages;
- galleries;
- public image feeds;
- screenshots;
- scanned documents;
- uploaded images;
- local folders.

Image processing can include OCR, captions, EXIF metadata, perceptual hashes, visual similarity, detected entities, detected locations, and links to relevant image regions.

### Documents and files

- PDF;
- Markdown;
- plain text;
- Word and OpenDocument documents;
- spreadsheets;
- presentations;
- archives;
- local folders;
- exported chats;
- research notes.

The original file, extracted text, page/slide/sheet location, metadata, and derived analysis remain linked.

### Structured and machine sources

- REST and GraphQL APIs;
- JSON and XML;
- CSV and spreadsheet feeds;
- public datasets;
- databases;
- Git repositories;
- GitHub, GitLab, and other forge events;
- webhooks;
- calendars;
- task systems;
- observability systems;
- custom scripts.

### Social and federated sources

Where access is permitted and technically available:

- Mastodon;
- Bluesky;
- Reddit;
- public Telegram channels;
- public Facebook pages;
- ActivityPub;
- community websites;
- other platforms through official APIs or user-provided credentials.

### Human-provided sources

- bookmarks;
- pasted URLs;
- uploaded files;
- notes;
- manually entered events;
- saved emails;
- custom source definitions;
- user-created webhooks.

---

## Free-first by design

Synoptic must be fully useful without paid data subscriptions or mandatory API keys.

The free baseline should support public feeds and webpages, sitemaps, public video metadata, permitted captions, local media and document files, local speech-to-text and OCR where available, public repositories, public datasets, manual URLs and uploads, webhooks, deterministic matching, local storage, exports, and scheduled collection.

Paid providers are optional extensions. Users may add their own keys for commercial search, commercial news databases, market data, social APIs, hosted LLMs, embeddings, translation, speech-to-text, OCR, vision, geocoding, maps, specialist data, and collaboration tools.

A paid provider may improve coverage or convenience, but Synoptic must remain operational when every paid provider is disabled.

Free software does not mean every source is free to copy. Synoptic must respect source terms, rate limits, robots rules where applicable, attribution, licensing, privacy, and deletion requirements. When full-text storage is not permitted, it should store permitted metadata, evidence links, and user-controlled local references instead.

---

## Evidence and provenance

Synoptic must preserve a path from every result back to its source.

Evidence may point to a URL, feed entry, webpage version, video timestamp, audio timestamp, PDF page, presentation slide, spreadsheet range, image region, API record, repository commit or issue, or local file location.

Every derived result should identify:

- where it came from;
- when it was published;
- when Synoptic collected it;
- what transformation was applied;
- why it matched the workspace;
- whether other sources support or contradict it;
- whether it is directly observed or inferred.

AI-generated text must never replace the original evidence.

Synoptic should distinguish between source text, deterministic extraction, model-generated summary, model-generated inference, user-entered notes, and unresolved uncertainty.

---

## Core workflow

1. Create a workspace.
2. Choose a blank workspace or a template.
3. Define the subject and scope.
4. Add topics, entities, locations, questions, and rules.
5. Discover and add sources.
6. Collect text, video, audio, documents, images, APIs, and other material.
7. Normalise and index the observations.
8. Deduplicate and cluster related material.
9. Review the evidence stream.
10. Save relevant items.
11. Annotate and connect evidence to claims.
12. Build a timeline or entity map.
13. Track changes and unanswered questions.
14. Create alerts or recurring briefings.
15. Export a cited report or research package.
16. Keep the workspace live for continued monitoring.

Users should never need to collect the same source twice because they switched between following and researching.

---

## Dashboard direction

The dashboard should be configurable rather than editorially fixed.

Possible panels include latest activity, what changed, important items, unread items, source health, topic activity, entity activity, timelines, evidence inboxes, research questions, claims and citations, contradictions, saved searches, open tasks, alerts, reports, notes, geographic views, video and audio segments, document excerpts, and API record changes.

Users should be able to add, remove, resize, rearrange, and save panels into multiple workspace-specific layouts. They should be able to filter by modality, source, topic, entity, location, priority, and date.

A technology workspace, a local-area workspace, and an incident workspace should be able to look different while using the same evidence model.

---

## Source architecture

Each connector should implement a common source contract:

- source identity;
- source type;
- modality;
- configuration;
- authentication method;
- fetch or subscription operation;
- rate-limit behavior;
- last successful observation;
- failure status;
- raw observation storage;
- normalised item output;
- provenance;
- deletion and update behavior;
- licensing and access notes;
- health metrics.

A connector may produce multiple normalised items. One video can produce metadata, transcript segments, keyframes, and events. One PDF can produce pages, tables, figures, and text sections. One API response can produce hundreds of records. One live stream can produce time-windowed observations.

---

## Processing pipeline

~~~text
Source discovery
      ↓
Connector or fetcher
      ↓
Raw response cache
      ↓
Parser and extractor
      ↓
Normalisation
      ↓
Deduplication and clustering
      ↓
Topic, entity, and rule matching
      ↓
Relevance ranking
      ↓
Evidence-linked observation
      ↓
Search, dashboard, alerts, reports, and exports
~~~

The pipeline should be modular and observable. A failed source must not stop all other sources from being processed.

---

## Current implementation

The repository currently contains a functioning deterministic backend and research foundation. Its verified status is maintained in ROADMAP.md.

Implemented:

- FastAPI backend;
- SQLite persistence;
- workspace creation and listing;
- RSS/Atom source registration;
- public webpage source registration;
- RSS ingestion;
- webpage extraction;
- topic matching;
- deterministic deduplication;
- source health tracking;
- per-source ingestion errors;
- ingestion run history;
- item filtering;
- JSON workspace export;
- Docker deployment;
- Docker Compose deployment;
- initial API tests.

The backend foundation and a functional Preact/Vite dashboard are present. The complete configurable workflow dashboard remains partial and is tracked in ROADMAP.md.

### Current API endpoints

- GET /health
- POST /api/workspaces
- GET /api/workspaces
- POST /api/workspaces/{workspace_id}/sources
- GET /api/workspaces/{workspace_id}/sources
- GET /api/workspaces/{workspace_id}/sources/health
- POST /api/workspaces/{workspace_id}/ingest
- GET /api/workspaces/{workspace_id}/ingestion-runs
- GET /api/workspaces/{workspace_id}/items
- GET /api/workspaces/{workspace_id}/export

### Example: create a workspace

~~~bash
curl -X POST http://127.0.0.1:8000/api/workspaces \\
  -H 'Content-Type: application/json' \\
  -d '{
    "name": "Open source security",
    "description": "Track security developments and research",
    "topics": ["security", "vulnerability", "python"]
  }'
~~~

### Example: add an RSS source

~~~bash
curl -X POST http://127.0.0.1:8000/api/workspaces/1/sources \\
  -H 'Content-Type: application/json' \\
  -d '{
    "name": "Example security feed",
    "url": "https://example.com/feed.xml",
    "kind": "rss"
  }'
~~~

### Example: add a webpage source

~~~bash
curl -X POST http://127.0.0.1:8000/api/workspaces/1/sources \\
  -H 'Content-Type: application/json' \\
  -d '{
    "name": "Example project page",
    "url": "https://example.com/project",
    "kind": "webpage"
  }'
~~~

### Example: run ingestion

~~~bash
curl -X POST http://127.0.0.1:8000/api/workspaces/1/ingest
~~~

### Example: search collected items

~~~bash
curl 'http://127.0.0.1:8000/api/workspaces/1/items?q=python&topic=security'
~~~

---

## Technology direction

### Backend

- Python;
- FastAPI;
- Pydantic;
- SQLite for local and single-user deployments;
- PostgreSQL for larger multi-user deployments;
- asynchronous HTTP clients;
- background jobs and scheduling;
- REST API;
- WebSocket or Server-Sent Events for live updates.

### Frontend

- Preact and JSX;
- Vite;
- responsive web application;
- accessible component system;
- progressive web application support;
- Tauri desktop packaging;
- optional mobile wrapper or later native clients.

### Deployment

- local desktop;
- Linux headless server;
- Docker;
- Docker Compose;
- VPS;
- home server;
- NAS;
- browser access from phones and tablets;
- Windows, macOS, and Linux desktop packages.

The web application is the primary interface so a headless server is a first-class deployment target rather than an afterthought.

### Architecture principles

- connectors are isolated from core processing;
- ingestion is idempotent;
- source failures are visible and recoverable;
- jobs are retryable and observable;
- credentials are separated from user data;
- every derived result has provenance;
- API and UI use the same application services;
- no hidden provider calls inside UI components;
- deterministic functionality remains available when AI is disabled;
- free connectors are production features, not demos;
- a modular monolith is preferred until splitting services is justified.

---

## Planned data model

Core entities:

- User;
- Workspace;
- WorkspaceMember;
- Follow;
- ResearchProject;
- Incident;
- ResearchQuestion;
- Topic;
- Entity;
- Location;
- Source;
- SourceGroup;
- Connector;
- FetchJob;
- RawObservation;
- NormalisedItem;
- ItemVersion;
- Evidence;
- Cluster;
- Claim;
- Annotation;
- Hypothesis;
- Relationship;
- TimelineEvent;
- Rule;
- Filter;
- Dashboard;
- Widget;
- Alert;
- Notification;
- Task;
- Report;
- Export;
- ProviderCredential;
- AuditEvent.

The system must preserve historical versions and the relationship between every summary, claim, or report and the exact records it used.

---

## Security and privacy

Requirements include encrypted secret storage, secure authentication, workspace permissions, CSRF and injection protection, SSRF protection for URL fetching, outbound request restrictions, HTML sanitisation, file upload validation, rate limits, audit logs, safe webhook handling, configurable retention, encrypted backups where configured, no secrets in logs, no credentials in client bundles, no telemetry by default, explicit opt-in diagnostics, and complete data export and deletion.

Private sources and private workspaces must remain private.

---

## Export and interoperability

Users must be able to export their work as JSON, CSV, Markdown, HTML, PDF, RSS, Atom, OPML, database backups, workspace configuration, and source/evidence bundles.

Potential integrations include GitHub, GitLab, email, calendars, task managers, Obsidian, Notion, Matrix, Slack, Discord, generic webhooks, local command-line tools, and user-created scripts.

Integrations remain optional and must not create platform lock-in.

---


### Deterministic research and voice mode

Synoptic's research path is evidence-first and deterministic by default. It should use rule-based matching, finite-state workflows, exact search, structured extraction, source lineage, claims, evidence fragments, timelines, contradictions, and transparent aggregation before any AI is invoked.

A small local model may optionally investigate a bounded evidence packet and produce a cited synthesis. It must never replace the original evidence, invent sources, discard contradictions, or make Synoptic unusable when disabled.

Users should also be able to use Synoptic by voice:

- push-to-talk commands;
- spoken research questions;
- optional hands-free mode;
- browser/system speech recognition;
- optional local whisper.cpp transcription;
- optional remote speech providers;
- visible transcripts and citations;
- optional text-to-speech;
- explicit confirmation for destructive or external actions.

Voice input must use the same deterministic command layer as typed input. The voice feature is an interface to Synoptic's research and evidence system, not a separate AI assistant.

## Roadmap

### Phase 1 — Repository and backend foundation

- establish project structure;
- define connector contract;
- define source and observation models;
- create database migrations;
- implement API foundation;
- add Docker development environment;
- add CI.

### Phase 2 — Free ingestion

- RSS and Atom;
- webpage monitoring;
- sitemap discovery;
- page-change tracking;
- manual URL import;
- source registry;
- scheduler;
- retries;
- rate limits;
- source health;
- ingestion history.

### Phase 3 — Processing pipeline

- extraction;
- normalisation;
- canonical URLs;
- content hashes;
- deduplication;
- clustering;
- rule engine;
- relevance scoring;
- entity extraction;
- location extraction;
- timelines.

### Phase 4 — Research and following

- follow configurations;
- research projects;
- incident templates;
- field templates;
- idea tracking;
- research questions;
- evidence inbox;
- annotations;
- claims;
- contradictions;
- tasks;
- reports.

### Phase 5 — Media and document sources

- PDF and document ingestion;
- local folders;
- image metadata and OCR;
- audio metadata and transcription;
- video metadata and captions;
- timestamped evidence;
- keyframe extraction;
- local speech-to-text;
- local vision and OCR.

### Phase 6 — User interface

- responsive web shell;
- source manager;
- workspace selector;
- activity stream;
- item detail view;
- evidence view;
- dashboard builder;
- saved layouts;
- timeline view;
- entity and relationship views;
- research workspace;
- responsive phone and tablet layouts.

### Phase 7 — Optional providers and integrations

- local model support;
- bring-your-own LLM keys;
- embeddings;
- translation;
- GitHub and GitLab;
- email and newsletters;
- social and federated connectors;
- webhooks;
- commercial providers;
- provider usage and cost tracking.

### Phase 8 — Scale and release

- PostgreSQL;
- multi-user workspaces;
- authentication and permissions;
- background worker scaling;
- backups and restore;
- desktop packages;
- mobile and PWA improvements;
- accessibility audit;
- security review;
- connector compliance documentation;
- signed releases;
- public documentation.

---

## Success criteria

Synoptic is successful when a new user can:

- install it without paying for data;
- create a custom workspace in minutes;
- follow or research any subject;
- add free sources;
- combine text, video, audio, images, documents, APIs, and repositories;
- receive useful updates;
- understand why every item was included;
- inspect the original evidence;
- track changes over time;
- identify corroboration and contradictions;
- create a cited briefing;
- export their work;
- run it locally or on a headless server;
- add paid providers only when they choose;
- continue using the platform if all paid providers are disabled.

---

## Design principles

1. The user defines the subject and scope.
2. Free functionality must be real, not a trial.
3. Paid providers are optional accelerators.
4. Every important result needs evidence.
5. Source failures must be visible and recoverable.
6. The platform must work without a hosted control plane.
7. No hidden data lock-in.
8. No fixed conflict-news identity.
9. No invented certainty.
10. Follow mode and research mode share one evidence base.
11. Any modality can be combined in one workspace.
12. Local and headless deployments are first-class.
13. AI must remain optional.
14. The interface should expose information, not bury it under decoration.
15. Synoptic should help users understand change, not merely collect links.

---

## Documentation

- [BRAINSTORMING.md](BRAINSTORMING.md) — complete product concept, competitive direction, architecture, and roadmap.
- [SOURCE_MODEL.md](SOURCE_MODEL.md) — modality-neutral source model, including video, audio, images, documents, APIs, and live sources.
- [RESEARCH_AND_TRACKING.md](RESEARCH_AND_TRACKING.md) — follow mode, research mode, incident mode, field mode, idea mode, evidence, and research workflows.

---

## Local development

### Requirements

- Python 3.11 or newer;
- pip;
- Docker and Docker Compose for container deployment.

### Run locally

~~~bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[test]"
uvicorn app.main:app --reload
~~~

Open the API documentation at:

- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/redoc

Run tests:

~~~bash
pytest
~~~

### Run with Docker

~~~bash
docker compose up --build
~~~

The SQLite database is stored in the synoptic-data Docker volume.

### Configuration

The current backend supports:

~~~bash
SYNOPTIC_DATABASE=/path/to/synoptic.db
~~~

Provider credentials will be added through secure configuration rather than committed files or frontend code.

---

## Project status

Synoptic is in early implementation.

The backend foundation is functional. The source model and research model are defined. The next development work is to expand the ingestion and evidence layer before building the full configurable dashboard.

The project is deliberately being built from the underlying source and evidence system outward:

1. sources;
2. ingestion;
3. normalisation;
4. evidence;
5. research and following;
6. alerts and exports;
7. dashboard;
8. desktop, mobile, and hosted deployment.

The goal is a durable, inspectable, free-first information system—not a demo feed and not a dashboard made of disconnected widgets.


## Additional capability specification

- [CAPABILITIES_AND_PRODUCT_PILLARS.md](CAPABILITIES_AND_PRODUCT_PILLARS.md) — knowledge graph, event detection, verification, automation, collaboration, publishing, offline operation, plugins, personal sources, local AI, source quality, profiles, and public/private publishing.
- [DISCOVERY_AND_FIRST_RUN.md](DISCOVERY_AND_FIRST_RUN.md) — automatic source discovery and the World Now first-run experience.
- [LIVE_STREAMING.md](LIVE_STREAMING.md) — generic live streaming from any authorised provider.
- [ACCESS_RESILIENCE.md](ACCESS_RESILIENCE.md) — alternate routes, remote collectors, and censorship resilience.
- [WHISTLEBLOWING.md](WHISTLEBLOWING.md) — secure whistleblowing and tip-line mode.

- [PLATFORM_COMPLETION_SPEC.md](PLATFORM_COMPLETION_SPEC.md) — universal search, multilingual support, geospatial and time-series analysis, APIs, mobile capture, governance, observability, recovery, accessibility, abuse prevention, packaging, and completion order.

- [OSINT_CAPABILITIES.md](OSINT_CAPABILITIES.md) — public-source collection, entity research, infrastructure OSINT, geospatial and media analysis, verification, timelines, and OSINT case management.

- [NON_CENSORSHIP_AND_USER_CONTROL.md](NON_CENSORSHIP_AND_USER_CONTROL.md) — unrestricted user-defined research scope, transparent ranking, source availability, and user-controlled filtering.

- [PROFILE_ROADMAP.md](PROFILE_ROADMAP.md) — the complete operational profile library, profile combinations, and staged rollout roadmap.


## Dashboard development

For the current laptop test build, use [LAPTOP_TESTING.md](LAPTOP_TESTING.md). It documents the verified source-run path and makes clear that this is a development/test build rather than a signed desktop installer.

The dashboard is a lightweight Preact/Vite application with three switchable workspace tabs:

- Command Center;
- Research Desk;
- Modular World View.

Run it locally:

~~~bash
cd frontend
npm install
npm run dev
~~~

The dashboard automatically assesses the browser and connection using available signals such as online state, connection quality, data-saver preference, device memory, CPU count, and viewport size. It reduces media and refresh traffic when resources are constrained and supports an offline shell through PWA caching.

The production Docker image builds and serves the dashboard together with the FastAPI backend.

### Linux desktop package

The repository includes a Debian package build for the Synoptic GUI. It bundles
the production dashboard and Python runtime dependencies, so a normal user does
not need to create a virtual environment, install npm packages, or run pip.

Build the installer from the repository:

~~~bash
./packaging/deb/build-deb.sh
~~~

Install and launch it:

~~~bash
sudo apt install ./synoptic_0.1.0_all.deb
synoptic
~~~

Synoptic stores its local SQLite database under
`~/.local/share/synoptic/synoptic.db`. The launcher starts the same local API
used by the headless deployment and opens the bundled GUI in an application
window when Chromium or Google Chrome is available, otherwise in the default
browser. The exact GUI target is documented in
[docs/design/SYNOPTIC_UI_REFERENCE.md](docs/design/SYNOPTIC_UI_REFERENCE.md).


## God’s Eye View integration roadmap

God’s Eye View findings are retained as supporting integration research. The authoritative implementation order and status are in [ROADMAP.md](ROADMAP.md).

It covers:

- source/provider manifests and normalized snapshots;
- evidence, claims, entities, locations, and provenance;
- typed tools and workflow runs;
- geospatial extraction, verification, routing, and reachability;
- deterministic voice commands and optional speech adapters;
- MCP/API integration;
- bounded small-model research;
- security, privacy, licensing, resource adaptation, testing, and phased delivery.

God’s Eye View is used as an architectural reference. Synoptic remains deterministic and usable with model inference disabled.


### AlternativeTo six-product integration

The God’s Eye View integration roadmap now includes the complete audit of all six alternatives listed on AlternativeTo: World Monitor, World Wide View, World Monitor GDELT, War Monitor, World News Pulse, and Mappit.

The expansion covers deterministic event intelligence, source-family deduplication, verification states, reconciliation, place-time research, historical replay, geospatial provenance, alert lifecycles, permissioned plugins, GDELT media signals, MCP/API parity, collaboration, and an optional isolated forecasting ledger.

See [ROADMAP.md](ROADMAP.md) for the authoritative plan and the God’s Eye View document for supporting research.

 
Forecasting is now a first-class roadmap capability. Synoptic will support transparent forecasts of future incidents, conflicts, disruptions, hazards, and other measurable outcomes using historical and live evidence. The deterministic forecasting path comes first; model-assisted forecasts remain optional, bounded, validated, and clearly separated from observed facts.


The Synoptic roadmap defines six canonical workflow modes: Follow, Research, Incident, Field, Idea, and Forecast. Only the capabilities marked Implemented in ROADMAP.md are currently complete.

Full details are in [GODS_EYE_VIEW_INTEGRATION_ROADMAP.md](GODS_EYE_VIEW_INTEGRATION_ROADMAP.md).

## Authoritative roadmap

The single source of truth for implementation order and completion status is [ROADMAP.md](ROADMAP.md).

## Verified repository baseline — 2027-01-02

The current implementation is a deterministic backend/research foundation, not the complete platform. It contains FastAPI, SQLite, source CRUD, RSS/Atom, webpages, GDELT, selected public data, universal lightweight ingestion, local file import, raw observations, provenance, evidence, claims, clustering, entities, timelines, research packets, deterministic commands, browser speech input, Preact/Vite, Docker, Debian packaging, and backend tests.

The full implementation status, unresolved defects, phase gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). In particular, offline synchronization, live streaming, alerts, geospatial intelligence, first-class workflow modes, forecasting, MCP, CLI, authentication, permissions, secure submissions, migrations, frontend/browser qualification, and hardened deployment are not yet complete.

## Sequence status

Any phases, batches, implementation orders, or rollout sequences written in this supporting document are historical or subject-specific source material. The only active implementation sequence is in [ROADMAP.md](ROADMAP.md).

End source copy.


### RESEARCH_AND_TRACKING.md

Original source copy, synchronized from main:

# Synoptic Research and Following Model

Synoptic must support both:

- **Following** something over time; and
- **Researching** something deliberately.

These are related but different workflows and should not be forced into one generic feed.

## 1. Follow mode

Follow mode is continuous monitoring.

A user can follow:

- a field;
- an idea;
- a person;
- an organisation;
- a product;
- a technology;
- a place;
- a market;
- a project;
- an incident;
- an event;
- a question;
- a set of sources;
- any combination of these.

A follow configuration contains:

- name;
- description;
- scope;
- tracked topics;
- tracked entities;
- locations;
- keywords and phrases;
- inclusion rules;
- exclusion rules;
- source groups;
- languages;
- update frequency;
- priority;
- alert policy;
- retention policy;
- dashboard view;
- notes.

Follow mode continuously collects new observations, detects changes, updates timelines, and alerts the user when configured conditions are met.

Examples:

- Follow the development of a technology.
- Follow a specific company and its competitors.
- Follow an incident as it develops.
- Follow a scientific field.
- Follow a local construction project.
- Follow an idea across articles, videos, papers, podcasts, and social sources.

## 2. Research mode

Research mode is an active investigation workspace.

It should help the user:

- define a research question;
- collect material from multiple modalities;
- search the collected evidence;
- save relevant items;
- annotate text, images, documents, audio, and video;
- create claims and supporting evidence;
- compare sources;
- identify contradictions;
- build a timeline;
- map entities and relationships;
- track unanswered questions;
- record hypotheses;
- separate facts from interpretations;
- create a briefing or report;
- share or export the result.

Research mode must never hide the original evidence behind an AI-generated answer.

## 3. Incident mode

Incident mode is a specialised research/following workspace for something that unfolds over time.

An incident could be:

- a security event;
- a product failure;
- a transport disruption;
- a natural event;
- a public controversy;
- a legal or regulatory development;
- a business crisis;
- a local event;
- any user-defined occurrence.

Incident mode should provide:

- start and end time;
- incident status;
- event timeline;
- first report;
- source chronology;
- corroboration;
- conflicting claims;
- affected entities and locations;
- current assessment;
- evidence attachments;
- open questions;
- change notifications;
- post-incident summary.

Incident mode must not define Synoptic's identity. It is one reusable workspace template.

## 4. Field mode

Field mode is for broad, long-running areas of interest:

- cybersecurity;
- climate;
- robotics;
- energy;
- medicine;
- education;
- economics;
- public policy;
- a technical discipline;
- any field the user defines.

Field mode should combine:

- source discovery;
- topic maps;
- entity tracking;
- new research;
- important developments;
- trend changes;
- recurring briefings;
- key sources;
- terminology;
- open questions;
- historical context.

The user controls the scope. Synoptic must not assume that every field is news-driven.

## 5. Idea mode

Idea mode follows the evolution of a concept, argument, proposal, standard, technique, or cultural idea.

It should support:

- alternative terminology;
- related concepts;
- origin and first appearance;
- people and organisations associated with it;
- supporting and opposing arguments;
- references across modalities;
- versions and changes;
- adoption signals;
- open questions;
- user-defined interpretation.

## 6. Shared evidence model

Follow mode and research mode must use the same underlying records.

A collected item can be:

- observed;
- matched;
- saved;
- annotated;
- linked to a claim;
- linked to an entity;
- placed on a timeline;
- marked as corroborating;
- marked as contradictory;
- cited in a report;
- excluded with a reason.

The user should never have to collect the same source twice just because they switched from following to researching.

## 7. Research objects

The data model should include:

- Workspace;
- Follow;
- ResearchProject;
- Incident;
- ResearchQuestion;
- Topic;
- Entity;
- Location;
- Source;
- Observation;
- Item;
- ItemVersion;
- Evidence;
- Claim;
- Annotation;
- Hypothesis;
- Relationship;
- TimelineEvent;
- Task;
- SavedSearch;
- Alert;
- Report;
- Export.

## 8. Research workflow

A typical workflow:

1. Create a workspace.
2. Choose a blank workspace or a template: Follow, Research, Incident, Field, or Idea.
3. Define the subject and scope.
4. Add keywords, entities, locations, and questions.
5. Discover and add sources.
6. Collect text, video, audio, documents, images, APIs, and other material.
7. Let Synoptic normalise, index, deduplicate, and classify observations.
8. Review the evidence stream.
9. Save relevant material.
10. Build a timeline, entity map, and claim set.
11. Track open questions.
12. Generate a cited briefing or export a research package.
13. Keep the workspace live for continued monitoring if desired.

## 9. Research versus AI

AI may help with:

- source discovery;
- query expansion;
- transcription;
- OCR;
- summarisation;
- clustering;
- entity extraction;
- comparison;
- question answering;
- report drafting.

AI must not:

- invent evidence;
- silently alter source content;
- present inference as fact;
- remove contradictory sources;
- replace the original source link;
- make the product unusable when AI is disabled.

Every generated statement should identify the evidence supporting it and whether it is:

- directly extracted;
- inferred;
- summarised;
- user-entered;
- unresolved.

## 10. Dashboard implications

The dashboard should support different layouts for different workspace types.

### Follow dashboard

- latest matching observations;
- what changed;
- alerts;
- source health;
- topic activity;
- timeline;
- saved filters.

### Research dashboard

- research questions;
- evidence inbox;
- claims and citations;
- notes;
- timeline;
- entity map;
- contradictions;
- tasks;
- report/export status.

### Incident dashboard

- incident status;
- chronology;
- live updates;
- affected entities;
- source confidence;
- corroboration;
- open questions;
- current assessment.

### Field dashboard

- developments;
- research papers;
- source map;
- terminology;
- trends;
- key entities;
- unanswered questions;
- recurring briefing.

Users should be able to switch modes or add mode-specific panels without moving their collected evidence.

## 11. Product rule

Synoptic is not only a place to consume updates.

It is a place to:

> follow a subject, investigate it, organise evidence about it, understand change over time, and produce a defensible result.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

## Sequence status

Any phases, batches, implementation orders, or rollout sequences written in this supporting document are historical or subject-specific source material. The only active implementation sequence is in [ROADMAP.md](ROADMAP.md).

End source copy.


### SOURCE_DIRECTORY.md

Original source copy, synchronized from main:

# Synoptic source directory layer

Synoptic is not limited to the curated seed catalog. The source directory layer searches public registries at request time and returns inspectable candidates that the user can add to a workspace.

## Directories

- Open Data Inception: a global directory of more than 2,600 open-data portals.
- Datashades CKAN registry: a public directory of CKAN portals.
- Humanitarian Data Exchange: humanitarian, health, disaster, geospatial, and economic datasets.
- Data.gov CKAN catalog: government, economic, environment, health, science, and geospatial datasets.
- Zenodo: research outputs, datasets, and software records.
- OpenAlex: scholarly works, institutions, authors, and topics.
- Crossref: public DOI and publication metadata.
- Hugging Face datasets: public research and machine-learning datasets.

## API

- `GET /api/source-directory`
- `q` searches a registry.
- `family` filters by source family.
- `registry` limits the search to one or more registries.
- `limit` controls the returned page.

The response preserves the source URL, directory provenance, family, data role, access mode, country metadata, and description. A directory result is only metadata until the user explicitly adds it to a workspace.

## Free-first behavior

The directory layer does not require a paid data subscription. Some registries may impose fair-use limits or optional keys at higher volume; those are not required for normal browsing. Paid providers remain optional extensions and are not part of the baseline.

## Scope

Directory records are not automatically ingested. Synoptic avoids downloading thousands of datasets blindly. It lets the user search, inspect, select, and then add the sources that match the workspace scope.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

End source copy.


### SOURCE_MODEL.md

Original source copy, synchronized from main:

# Synoptic Source Model

Synoptic must support any source type that can provide information. RSS is only one connector, not the product's underlying assumption.

## Source principle

A source is anything that can produce observable information over time or on demand:

- text;
- web pages;
- feeds;
- video;
- audio;
- images;
- documents;
- structured data;
- software repositories;
- social/federated content;
- live streams;
- local files;
- user notes and submissions.

Every source must pass through a common pipeline while retaining modality-specific metadata and evidence.

## Source families

### Text and web

- RSS and Atom;
- JSON feeds;
- HTML pages;
- sitemaps;
- press-release pages;
- blogs;
- documentation;
- public forums;
- newsletters;
- email;
- user-pasted URLs;
- webpage change monitors.

### Video

- YouTube channels, playlists, and individual videos;
- Vimeo and other public video platforms;
- livestream metadata;
- public video RSS feeds;
- user-uploaded video files;
- local folders;
- webcam or network streams where explicitly configured;
- recorded meetings and presentations;
- public archives.

Video ingestion should be layered:

1. collect metadata, title, description, creator, URL, publication time, and tags;
2. obtain captions or transcripts when available;
3. optionally run local speech-to-text;
4. split transcripts into timestamped segments;
5. optionally extract keyframes;
6. optionally run OCR on keyframes;
7. optionally identify scenes, objects, locations, and named entities;
8. index transcript segments and visual evidence;
9. link every finding to the video timestamp and original source.

Synoptic should not need to download or redistribute the entire video to be useful. Metadata, permitted captions, user-provided files, local analysis, and timestamped links should be supported independently.

### Audio

- podcasts;
- radio and public audio feeds;
- YouTube audio;
- recorded meetings;
- local audio files;
- public livestream audio;
- user-provided recordings.

Audio processing can include metadata, transcript, speaker segments, timestamps, topics, entities, and searchable quotations.

### Images

- image pages;
- image galleries;
- public image feeds;
- uploaded images;
- screenshots;
- scanned documents;
- local folders;
- thumbnails and previews.

Image processing can include OCR, captions, EXIF metadata, perceptual hashes, visual similarity, detected entities, and links back to the original.

### Documents and files

- PDF;
- Markdown;
- plain text;
- Word and OpenDocument files;
- spreadsheets;
- presentations;
- archives;
- local folders;
- network-mounted folders;
- exported chat histories;
- user notes.

The original file, extracted text, metadata, page/slide/sheet location, and derived analysis must remain linked.

### Structured and machine sources

- REST and GraphQL APIs;
- JSON and XML;
- CSV and spreadsheet feeds;
- public datasets;
- databases;
- Git repositories;
- GitHub/GitLab/Forgejo events;
- webhooks;
- calendars;
- task systems;
- observability systems;
- custom scripts.

Structured sources should preserve the original payload, schema/version, request time, and record-level provenance.

### Social and federated sources

- Mastodon;
- Bluesky;
- Reddit;
- public Telegram channels;
- public Facebook pages;
- public community sites;
- ActivityPub;
- other platforms through official APIs or user-provided credentials.

Platform terms, authentication, rate limits, privacy, and deletion behavior must be handled per connector.

### Live sources

Later versions may support:

- live video;
- live audio;
- network streams;
- telemetry;
- event/webhook streams;
- continuously changing pages.

Live sources should produce time-windowed observations rather than pretending that a stream is one permanent document.

## Common source contract

Every connector must implement a common contract:

- source identity;
- source type and modality;
- configuration;
- authentication method;
- fetch or subscription operation;
- rate-limit behavior;
- last successful observation;
- failure status;
- raw observation storage;
- normalised item output;
- provenance;
- deletion/update behavior;
- licensing and access notes;
- health metrics.

A connector may produce one or more normalised items. For example:

- one video can produce metadata, transcript segments, keyframes, and detected events;
- one PDF can produce pages, tables, figures, and text sections;
- one API response can produce hundreds of records;
- one live stream can produce time-windowed observations.

## Common evidence model

Every derived result must link to its evidence:

- URL;
- file ID;
- video timestamp;
- audio timestamp;
- page number;
- slide number;
- spreadsheet cell or range;
- API record ID;
- repository commit or issue;
- image region where available;
- collection time;
- transformation used.

This lets a user inspect the original material instead of trusting an unexplained summary.

## Free-first source policy

The free baseline should support:

- public RSS/Atom;
- public web pages;
- public sitemaps;
- public video metadata and feeds;
- permitted captions;
- local video/audio/image/document files;
- local speech-to-text and OCR where available;
- public repositories;
- public datasets;
- manual URLs and uploads;
- webhooks and user-controlled scripts.

Optional credentials may unlock:

- commercial APIs;
- platform APIs;
- premium transcripts;
- hosted speech-to-text;
- hosted OCR;
- hosted vision models;
- licensed databases;
- paid search indexes;
- specialist data feeds.

Paid services must expand coverage or convenience, not be required for the platform to function.

## UI implications

The source manager must allow users to add:

- a URL;
- a feed;
- a channel;
- a playlist;
- a podcast;
- an email address;
- a file or folder;
- an API;
- a repository;
- a webhook;
- a live stream;
- a custom connector.

The dashboard should identify the modality of each item with clear icons and filters:

- text;
- video;
- audio;
- image;
- document;
- structured record;
- live observation.

The same workspace can combine all modalities. A user should be able to ask for:

- every new article and video about a topic;
- changes in a website and a repository;
- new podcast episodes with matching transcript segments;
- video evidence related to an event;
- updates across documents, APIs, and social sources;
- a timeline combining text, audio, video, and structured observations.

## Implementation order

1. Keep the existing RSS and webpage connectors.
2. Generalise the connector and observation interfaces.
3. Add source type and modality metadata.
4. Add local document ingestion.
5. Add YouTube/public video metadata and transcript ingestion.
6. Add audio and local media transcription.
7. Add image OCR and metadata extraction.
8. Add repository and API connectors.
9. Add live-source abstractions.
10. Add modality-aware dashboard filters and evidence views.

Synoptic is an information aggregation platform, not an RSS reader with extra buttons.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

## Sequence status

Any phases, batches, implementation orders, or rollout sequences written in this supporting document are historical or subject-specific source material. The only active implementation sequence is in [ROADMAP.md](ROADMAP.md).

End source copy.


### WHISTLEBLOWING.md

Original source copy, synchronized from main:

# Whistleblowing and Secure Tip-Line Mode

Synoptic may include an optional whistleblowing mode for organisations, journalists, researchers, NGOs, watchdogs, and trusted groups that need to receive sensitive reports and evidence.

This is not a normal contact form and must not share the normal application's data model or logging behavior.

## Core purpose

A configured recipient organisation can publish a secure submission endpoint where a source can:

- submit a report anonymously;
- submit confidentially with an identity;
- upload documents, images, audio, and video;
- describe an incident;
- answer structured questions;
- communicate through a protected follow-up channel;
- check the status of a report using a secret receipt;
- send additional evidence later.

Synoptic should not become the default recipient of every report. Each secure tip line must have an explicitly configured recipient organisation and clearly display who operates it.

## Use proven architecture

The project should study and, where appropriate, integrate with or deploy established open-source systems such as SecureDrop and GlobaLeaks rather than inventing a new anonymous-submission protocol.

SecureDrop uses Tor, limits metadata collection, encrypts submissions, separates journalist review from the public-facing service, and recommends isolated environments for opening submitted files. GlobaLeaks provides encrypted reports, anonymous follow-up, multimedia exchange, audit logs, configurable retention, and Tor integration. These are reference architectures, not features to copy casually.

## Submission modes

### Anonymous

The system collects no declared identity and minimises network, browser, device, and account metadata.

The source receives a secret receipt or passphrase that allows them to return to the report.

### Confidential

The source provides an identity to the recipient, but the platform protects the report and limits access to authorised recipients.

### Identified

The source chooses to provide contact information and accepts ordinary identity handling.

The selected mode must be clearly displayed before submission.

## Security architecture

A secure tip line should include:

- a dedicated submission service;
- a separate recipient/reviewer service;
- end-to-end encryption or client-side encryption where possible;
- encryption at rest;
- narrowly scoped recipient keys;
- secure key rotation;
- separate administrative and recipient roles;
- Tor onion-service support where appropriate;
- no third-party analytics;
- no advertising scripts;
- no persistent tracking cookies;
- minimal or zero IP logging;
- minimal browser and device logging;
- strict retention and deletion policies;
- security audit logging that does not reveal source identity;
- rate limiting designed not to create identifying patterns;
- abuse protection that does not require invasive identity collection.

The public submission service should not be able to decrypt reports. Reviewers should access reports through a separate authenticated environment.

## File handling

Submitted files are dangerous as well as sensitive.

The review workflow should:

1. receive the encrypted file;
2. preserve the original in restricted storage;
3. create a safe working copy;
4. scan for malware in an isolated environment;
5. extract metadata only in a controlled environment;
6. create a metadata-scrubbed derivative where appropriate;
7. prevent automatic opening or rendering on ordinary workstations;
8. record the transformation history;
9. let the reviewer compare original and sanitised versions;
10. delete temporary processing copies according to policy.

Supported evidence may include:

- PDF;
- office documents;
- images;
- screenshots;
- audio;
- video;
- archives;
- source code;
- database exports;
- emails;
- logs;
- structured data.

Metadata cleaning must never be treated as proof of anonymity. A document can identify its source through content, writing style, unique access, timestamps, or other contextual clues.

## Secure follow-up

A source should be able to return without creating a normal account.

The follow-up channel should support:

- secure messages;
- recipient replies;
- additional uploads;
- questions and answers;
- requests for clarification;
- source-controlled deletion where appropriate;
- notification of report status;
- secret receipt or passphrase authentication.

The system should warn that losing the secret receipt may make recovery impossible unless the recipient has configured an approved recovery mechanism.

## Recipient workflow

Recipients need a controlled case workspace:

- new reports;
- triage status;
- severity;
- category;
- assigned reviewers;
- evidence inventory;
- secure notes;
- source conversation;
- claims and verification;
- related reports;
- timeline;
- legal or editorial review;
- publication decision;
- retention deadline;
- deletion status;
- audit history.

Reports should be separated by tenant or organisation. A recipient must not see another organisation's reports.

## Integration with Synoptic research

A recipient may convert an accepted report into a Synoptic research project or incident workspace.

The conversion must be deliberate and auditable.

The system should preserve:

- original report;
- original attachments;
- sanitized working copies;
- source-provided claims;
- reviewer notes;
- verification status;
- chain of custody;
- access history;
- publication decisions.

Sensitive reports must never automatically appear in public dashboards, shared workspaces, search indexes, AI context, analytics, or exports.

## AI restrictions

AI processing must be disabled by default for whistleblower submissions.

If an organisation explicitly enables AI:

- the organisation must choose local or external processing;
- external providers require explicit consent and configuration;
- source identity and unnecessary metadata should be removed first;
- private reports must not be used to train external models;
- prompts and outputs must be access-controlled;
- every generated claim requires source evidence;
- reviewers must be told when AI was used;
- model failure must not change the original evidence;
- the organisation must be able to disable AI immediately.

Local processing is preferred for sensitive reports.

## Threat model

The deployment must explicitly document which threats it addresses:

- ordinary network surveillance;
- malicious hosting providers;
- database compromise;
- stolen backups;
- compromised reviewer workstation;
- malicious uploaded files;
- unauthorised recipients;
- insider misuse;
- traffic analysis;
- source self-identification;
- legal demands;
- denial of service;
- malicious or fraudulent submissions.

No system can guarantee perfect anonymity. The product must not make such a promise.

The source-facing interface should provide clear operational-security guidance, including warnings that:

- the user's network may observe that they visited a service;
- uploaded files may contain identifying metadata;
- writing style and unique access can reveal identity;
- a source's device may be compromised;
- the recipient's organisation may be compelled or compromised;
- the platform cannot protect a source who voluntarily reveals their identity.

## Deployment model

A secure tip line should be deployable:

- on infrastructure controlled by the recipient organisation;
- as a dedicated isolated installation;
- behind a Tor onion service;
- on a separate server from ordinary Synoptic workspaces;
- with offline or air-gapped review capability;
- with encrypted backups controlled by the recipient;
- without requiring the central Synoptic project to receive report contents.

Hosted deployments must clearly identify the hosting operator and data jurisdiction.

## Retention and deletion

The recipient controls retention policy.

The system should support:

- short default retention;
- per-report retention;
- automatic expiry;
- secure deletion workflows;
- deletion of temporary processing files;
- backup expiration;
- legal hold;
- export to controlled offline storage;
- audit records that avoid leaking report content or identity.

Keeping sensitive data forever increases risk and should not be the default.

## Public publishing

Whistleblowing mode must separate:

- receiving a report;
- investigating a report;
- verifying evidence;
- deciding whether to publish;
- publishing a redacted result.

No report should be published automatically.

If a report becomes public, the organisation must choose:

- what evidence to publish;
- what metadata to remove;
- what source identity protections remain;
- whether the source has agreed to publication;
- whether legal and safety review is complete.

## Acceptance criteria

Whistleblowing mode is successful when:

1. an organisation can deploy an isolated tip line;
2. a source can submit anonymously or confidentially;
3. submissions are encrypted in transit and at rest;
4. the service minimises identifying metadata;
5. files are processed in an isolated review workflow;
6. the source can return for secure follow-up;
7. recipients can triage and verify reports;
8. sensitive reports cannot enter normal dashboards accidentally;
9. AI is disabled by default;
10. retention and deletion are explicit;
11. the deployment documents its threat model;
12. the system never promises perfect anonymity;
13. the design is independently audited before high-risk use.

## Important implementation rule

Synoptic should not write its own cryptographic protocol for this feature. It should integrate mature, externally reviewed components and follow established secure-submission architectures.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

End source copy.


### docs/design/SYNOPTIC_UI_REFERENCE.md

Original source copy, synchronized from main:

# Synoptic UI reference

![Approved Synoptic interface reference](./synoptic-ui-reference.webp)

This image is the approved visual reference for the Synoptic desktop GUI. It is
not a KILN reference and it is not optional inspiration. The installed GUI must
retain this three-mode presentation:

- **Command Center** — high-density monitoring, evidence stream, alert queue,
  source health, and timeline.
- **Research Desk** — project tree, question/evidence workflow, source
  inspector, citations, timeline, and notes.
- **Modular World View** — configurable map, live source, activity chart,
  source grid, global timeline, watchlist, and widget area.

The reference defines the visual hierarchy, dark shell, typography scale,
panel density, sidebar navigation, top search bar, workspace switching, and
three-mode selector. Existing Synoptic capabilities remain underneath this
interface: source ingestion, independent source health, evidence retention,
research packets, search, discovery, voice commands, analysis, exports,
adaptive resource mode, and headless API operation.

KILN may only contribute implementation code where it helps produce a reliable
Linux desktop package. It does not define Synoptic's appearance, navigation, or
product scope.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

End source copy.

## Phase 0 qualification evidence — 2027-01-02

GitHub Actions workflow run 128 completed successfully for commit ccce2187411f9ac42471d708d3dd394a35fc85b0: frontend production build, backend pytest invocation, API health smoke test, Debian build, package validation, and extracted-package smoke checks passed according to the existing workflow.

This does not close G0. The workflow does not yet cover browser behavior, frontend tests, Docker runtime, actual Debian installation/launcher behavior, migrations, security, accessibility, offline synchronization, or the complete failure-state contract. Those gaps remain active Phase 0 work.

## Archive delta

The synchronized archive's PLATFORM_IMPLEMENTATION_LEDGER.md copy was refreshed after the Phase 0 qualification evidence update. Current ledger blob SHA: cc01b4ba70375e57db132aa4a0c070b41c7a3c5e.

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

## Phase 0 qualification update — 2027-01-02T00:50Z

Source ingestion is now transactional per source: raw observation creation,
health events, normalized items, provenance, source state, and scheduled-job
state commit together or roll back together. A forced-processing-failure
regression test verifies that raw observations, items, and health events are
not left behind. The complete local suite reports 117 passed; qualification
runs 197 and 199 passed, with run 198 still completing. G0 remains OPEN for
the remaining Phase 0 work.

## Phase 0 qualification batch — browser, security, accessibility, offline, API, archive

The six requested qualification points are implemented in one batch:

- browser qualification script with mocked API contract and route navigation;
- security tests remain enforced through the centralized outbound URL policy;
- accessibility checks reject unlabeled buttons and form controls;
- offline/PWA checks verify the offline runtime state, manifest, and service-worker API;
- OpenAPI route/error contract tests cover the required Phase 0 surfaces;
- `ROADMAP_ARCHIVE_MANIFEST.json` and `scripts/refresh_archive_manifest.py` provide a reproducible 111-file SHA-256 archive manifest, verified locally.

Local evidence: 119 backend tests passed, frontend unit tests passed, frontend
production/PWA build passed, Python compilation passed, and the archive
manifest verified. GitHub Actions run 208 passed the browser, accessibility,
offline/PWA, API, archive, Debian-package, Docker, and backend qualification
steps. This six-point qualification batch is CLOSED. G0 remains OPEN only for
any separate Phase 0 ledger items outside this batch; Phase 1 remains locked.

### Source history and staleness slice — completed

Successful ingestion now compares raw-observation hashes and records a
`content_changed` source-history event containing the previous hash, current
hash, and fetched-item count. The source staleness API reports
never-collected, fresh, refresh-due, and unparseable-timestamp states from the
configured refresh interval and latest successful collection. Regression
coverage is complete and the local backend suite reports 121 passed. Broader
source-diff presentation and staleness UI remain separate work; this backend
slice is closed.

## P0-015 — Browser voice-command safety

Status: Implemented and tested. Phase 0 remains active; this item does not
unlock Phase 1.

Browser speech recognition never executes a transcript automatically. It sends
recognized text to the canonical `/commands` endpoint as a preview. The API
creates a short-lived, single-use command session and returns the interpreted
intent, slots, explanation, expiry, and one-time confirmation token. The browser
shows that preview and provides explicit Confirm and Cancel actions. Confirmation
reuses the canonical command executor used by typed/API commands.

The server rejects missing, invalid, already-consumed, expired, cross-workspace,
or text-mismatched sessions. Cancellation is persisted and cannot be replayed.
Preview, cancellation, rejection, expiry, confirmation, execution, and failure
events are stored in workspace-scoped `command_audit_events` and exposed through
the command-audit API. Tokens are stored only as hashes; no audio is stored.

Acceptance evidence: backend tests cover preview isolation, canonical
confirmation, replay rejection, cancellation, stale-text rejection, expiry, and
audit reads; browser qualification stubs speech input and verifies preview plus
explicit confirmation; frontend tests and the production build pass.

## Consolidated Phase 0 batch — connector, voice safety, deployment, and UI integrity

The live implementation now reconciles the connector catalog/schema/dispatcher
contracts for Atom, weather, FIRMS, and ReliefWeb; adds safe preview-confirm-
cancel voice sessions with expiry, replay protection, stale-text/workspace
protection, and audit records; hardens Docker/Debian/dependency/version/PID/
migration/backup/restore/CI deployment paths; and exposes source freshness and
history in the Sources view while surfacing analysis subsystem failures.

Local evidence: 134 backend tests passed; frontend tests/build, Python
compilation, deployment qualification, database migration/backup/restore, and
archive checks passed. GitHub Actions run 214 passed every qualification stage:
browser, accessibility/PWA, deployment, migration/backup/restore, archive,
backend, API smoke, Debian packaging/install smoke, and Docker runtime smoke.
This consolidated batch is CLOSED. G0 remains open only for separate Phase 0
items not included in this batch; Phase 1 remains locked.
