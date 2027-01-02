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
| Evidence-linked items | Implemented | URLs, hashes, raw observations, provenance, evidence fields, parser-created exact locations, claims, annotations, and API routes are present and tested; modality-specific locator coverage remains incomplete. |
| Search | Partial | SQLite FTS now supports source/language/country/date plus modality, observation type, evidence presence, evidence confidence, and entity filters; semantic, location, multilingual, and Boolean query workflows remain. |
| Deterministic analysis | Partial | Clustering, explainable incident suggestions, entity extraction, timeline rows, graph API, rebuild/list APIs, and tests are wired. Stable alias/entity normalization is tested as a service but is not the path used by the rebuild endpoint; reviewed incidents and richer graph history remain. |
| Research packet | Partial | Research questions, persisted research-project records, search-backed packets, evidence, claims, annotations, support/contradiction links, verification status, exact locations, hypotheses, links, and tasks exist; report review and automation workflows remain. |
| Dashboard modes | Partial | Command Center, Research Desk, Modular World View, source management, file import, and API-backed views exist; documented mode workflows are incomplete. |

## Universal source and ingestion system

| Capability | Status | Boundary |
|---|---|---|
| RSS/Atom | Implemented | Feed connector and tests. |
| HTML/webpages/change monitoring | Partial | Collection exists; change detection and archival policy do not. |
| JSON/JSON-LD | Partial | JSON envelopes and JSON-LD media metadata exist; generic JSON-LD graph extraction does not. |
| XML/CAP | Implemented | Universal XML/CAP normalisation and tests. |
| CSV/spreadsheets | Partial | CSV and XLSX extraction now produce sheet-located observations when optional `openpyxl` is installed; legacy XLS and range-aware editing remain. |
| Sitemaps/pagination | Partial | Sitemap extraction exists; general pagination traversal does not. |
| Press releases, documentation, blogs, newsletters, forums | Partial | Reachable feeds/pages work; dedicated discovery/classification connectors do not. |
| Public video/audio metadata | Partial | Generic remote/local media inspection works; platform-specific channel/playlist/radio collectors do not. |
| Captions/transcript segments | Partial | Linked WebVTT/SRT/plain transcript parsing creates timestamped observations; automatic platform transcript acquisition is incomplete. |
| Local speech-to-text | Partial | Optional local `faster-whisper` transcription endpoint exists with explicit dependency failure; model packaging, resumable jobs, and timestamp evidence persistence remain. |
| Image pages/galleries/screenshots/OCR | Partial | Local optional Tesseract OCR and image-region evidence contracts exist; gallery discovery, screenshot capture, and automatic region extraction remain. |
| PDF/office/Markdown/archives/spreadsheets/presentations | Partial | PDF, DOCX, ODT, Markdown, text, CSV, HTML, JSON, bounded ZIP/TAR extraction, XLSX, PPTX, and page/slide/sheet locators exist; legacy formats and full office fidelity remain. |
| GitHub/GitLab/Forgejo | Partial | Public repository event adapters exist for GitHub, GitLab, Forgejo, and Gitea; authenticated/private event streams and complete event schemas remain. |
| Social/federated sources | Planned | No dependable connector set with terms/authentication/deletion handling. |
| Webhooks/calendars/tasks/observability/scripts | Partial | Webhook event ingestion, ICS calendar extraction, and telemetry JSON normalization exist; outbound webhook delivery, task/calendar mutation, and broader observability remain. |
| Local folders/mounted folders/bookmarks/notes/emails/submissions | Partial | Directory helper and single-file upload exist; the other integrations do not. |
| Live streams/telemetry | Partial | Metadata and timestamp-ready observations exist; continuous windowed collection does not. |
| Connector contract/plugin SDK | Partial | Connector result, raw payload, normalisation, health, provenance, and retries exist; stable third-party SDK/lifecycle/isolation do not. |

## Follow, research, incident, field, and idea workflows

| Capability | Status | Boundary |
|---|---|---|
| Follow configurations | Partial | Persisted follow records, status, scope, config, links, tasks, deterministic include/exclude rules, alert records, acknowledgement, and explicit evaluation exist; retention scheduling, entity/location rules, outbound notifications, and continuous automatic execution remain. |
| Research projects | Partial | Persisted research-project records, status, config, links, tasks, research questions, packets, claims, annotations, evidence, and hypotheses exist; report drafts, review workflow, and project automation remain. |
| Incident lifecycle | Partial | Persisted incidents with open/monitoring/resolved/archived status, assessment, dates, links, tasks, clusters, reviewable suggestions, chronology events, and explicit status transitions exist; incident-specific corroboration/contradiction and automatic state transitions remain. |
| Field mode | Partial | Persisted field-track records with status, config, links, tasks, geolocated field reports, and queued report operations exist; full low-bandwidth service layers, media/voice capture, and route status remain. |
| Idea mode | Partial | Persisted idea-track records with status, config, links, and tasks exist; no concept/argument/proposal/terminology model or idea-specific workflow exists. |
| Shared evidence across modes | Partial | Shared workspace items/raw observations/provenance provide a base; cross-mode workflows do not. |

## Evidence, verification, and knowledge graph

| Capability | Status | Boundary |
|---|---|---|
| Exact evidence locations | Partial | Parser locators are persisted into evidence fragments and evidence_locations, with structured line/character/page/slide/row/frame/time/JSON/region fields. Automatic extraction for every future modality remains incomplete. |
| Source text/extraction/inference/model/user-note labels | Implemented | Evidence records now carry explicit role, origin, transformation, model, creator, confidence, and parent-evidence fields; raw observations and provenance remain linked. |
| Claims and claim/evidence links | Implemented | Claims service, persistence, REST creation/listing, evidence links, and tests. |
| Corroboration and contradiction | Implemented | Explicit support, contradiction, neutral stance, mixed-evidence status, rationale, and API-linked evidence. |
| Source history/change/supersession/staleness | Partial | Source creation, updates, and deletion are persisted in source_history; explicit item relations now preserve supersedes/revision links alongside health timestamps, hashes, raw observations, and runs. Automatic content-diff and staleness views remain. |
| Entity and knowledge graph | Implemented | Alias-aware deterministic normalized entities, stable IDs, aliases, confidence, provenance, relationship normalization, rebuild persistence, graph endpoint, and tests exist; translation/history remain. |
| Event clustering | Implemented | Deterministic clusters and explainable incident suggestions are available through tested services and REST endpoints; reviewed incident lifecycle remains. |
| Verification view | Implemented | Research Desk now exposes a verification workspace backed by claims, explicit evidence links, annotations, statuses, and a policy boundary; a larger report-review editor remains. |

## Search, analysis, and presentation

| Capability | Status | Boundary |
|---|---|---|
| Universal search | Partial | FTS indexes normalised items, including imported documents/media, with deterministic AND queries plus explicit quoted phrases/OR expressions; modality-complete indexing does not. |
| Advanced filters | Partial | Text/date/source/language/country, modality, observation type, evidence presence/confidence, entity, and bounded location-radius filters exist; semantic and multilingual search remain. |
| Multilingual handling | Planned | Language metadata can be carried; detection, translation, aliases, and translation provenance do not exist. |
| Timelines/time series/change points | Partial | Timeline rows and deterministic hour/day/week/month summaries now include deltas, percentage changes, and conservative change-point flags; event chronology review, snapshots, and richer change-point analysis remain. |
| Source/perspective comparison | Partial | Source comparison summarizes observations, countries, freshness, modality, and evidenced records; framing, omissions, and diversity controls do not. |
| Geospatial primitives | Implemented | Conservative explicit-coordinate extraction, WGS84 validation, country/region normalization, provenance, distance, radius, geofence helpers, persisted locations, item links, and source-backed map markers are tested and exposed through the geospatial APIs. Geocoding remains intentionally absent. |
| Cited reports/exports/briefings | Partial | `/research/report` produces a deterministic evidence packet with source citations, claims, evidence, and policy boundary; HTML/PDF authoring, review, and publishing remain. |

## Field, emergency, resilience, OSINT, profiles, and secure submissions

| Capability group | Status | Boundary |
|---|---|---|
| CAP and warning feeds | Partial | CAP parsing and some public connectors exist; broad national/local coverage is incomplete. |
| Hazard/road/service/emergency layers | Partial | Area observation storage, persisted location markers, and area-awareness query primitives exist; dedicated hazard/road/service source packs remain. |
| Route and area awareness | Partial | Route-awareness accepts user-supplied waypoints and returns nearby indexed source-backed observations with distances and limitations; it does not calculate navigable routes or assert safety. |
| Community reports and follow-up | Partial | Text field reports with optional coordinates, status, timestamps, evidence references, and workspace retrieval exist; voice/media capture, review, notification, and full follow-up workflow remain. |
| Offline maps/cache/queued sync/resumable sync | Partial | A durable per-workspace offline operation queue with payloads and status exists; local map packs, conflict-aware replay, resumable synchronization, and low-bandwidth transport remain. |
| User-controlled alternate transport and outage diagnosis | Planned | No implementation. |
| OSINT discovery | Partial | Catalog, live directories, web search, and Wikidata lookup exist; broad global discovery/ranking is incomplete. |
| Passive infrastructure/public-record research | Planned | No dependable complete modules. |
| Media forensics | Partial | Metadata, linked captions, timestamps, optional OCR, bounded ffmpeg keyframe extraction, and image-region evidence contracts exist; similarity, durable keyframe storage, and source history remain. |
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

## Live Phase 0 qualification status — 2027-01-02T00:31Z

The authoritative roadmap remains `ROADMAP.md`. After merging PRs 2 and 3,
the current local qualification evidence is:

- backend: `python -m pytest -q` — 114 passed, 2 deprecation warnings;
- frontend: `npm run build` — passed, including PWA generation;
- merged PRs: #2 and #3 are merged into `main`;
- remaining gate: post-merge GitHub Actions Debian/Docker run 179, followed by
  archive/hash refresh and the remaining migration, transaction, evidence,
  metadata, browser, security, accessibility, offline, and API-contract
  qualification work.

G0 remains OPEN. This evidence does not authorize Phase 1.

### Qualification update

GitHub Actions run 184 passed after the Debian packaging scripts' executable
modes were restored. This closes the current post-merge Debian/Docker
qualification failure, but it does not close G0; the remaining Phase 0 work and
archive/hash refresh are still required.

The source metadata reconciliation slice is now verified by a regression test;
the complete local backend suite reports 115 passed. G0 remains OPEN.

The schema/evidence batch is now qualified: migration tests, multiple evidence
locations, and the plural locations API are covered; the full local suite is
116 passed, and GitHub Actions runs 193–195 passed. G0 remains OPEN for the
remaining Phase 0 work.

The ingestion transaction batch is now recorded: local suite 117 passed, and
the transactional rollback regression is covered. GitHub qualification runs
197 and 199 passed; run 198 is still completing. G0 remains OPEN.

The six-point Phase 0 qualification batch is now implemented: browser/API
contract checks, centralized security coverage, accessibility checks, offline
runtime/PWA checks, OpenAPI contract tests, and a reproducible 111-file
SHA-256 archive manifest with a verification script. Local backend tests remain
119 passed; frontend tests/build and archive verification passed. GitHub Actions
run 208 passed the browser, accessibility, offline/PWA, API, archive,
Debian-package, Docker, and backend qualification steps. This six-point batch
is CLOSED. G0 remains OPEN only for separate Phase 0 ledger items outside this
batch; Phase 1 remains locked.

### Source history and staleness slice

Successful ingestion now compares raw-observation hashes and records a
`content_changed` source-history event containing the previous hash, current
hash, and fetched-item count. The new source staleness endpoint reports
never-collected, fresh, refresh-due, and unparseable-timestamp states from the
configured refresh interval and latest successful collection. Regression
coverage verifies both contracts; the local suite is now 121 passed. This
backend slice is complete. Broader source-diff presentation and staleness UI
remain separate work.
## Phase 0 connector-contract batch — atom, weather, FIRMS, ReliefWeb

The active connector-contract defects are implemented as one complete change set.
`atom` is now an explicit schema and dispatcher feed kind. `weather` accepts
`latitude`/`longitude` or `lat`/`lon` plus optional `forecast_days`. `firms` is
now a valid source kind and dispatches `map_key`, `west`, `south`, `east`,
`north`, and optional `days`. `reliefweb` passes the required `appname` from
the source URL and rejects missing configuration before any network request.
The catalog advertises weather and FIRMS as their actual connector kinds and
marks the FIRMS key as required. ReliefWeb's required source URL form is
`https://api.reliefweb.int/v1/reports?appname=<registered-app-name>`. Regression
tests cover success and missing-configuration paths and assert that every
advertised public connector has a schema kind.

## P0-015 — Browser voice-command safety — complete

Voice recognition now submits transcripts to the canonical command endpoint for
preview only. The API creates an expiring, single-use command session with a
hashed confirmation token. The frontend displays the interpreted command and
offers explicit Confirm and Cancel actions. Confirm executes through the same
canonical command executor as typed/API commands; it does not use a separate
voice implementation.

Stale, expired, replayed, invalid-token, cross-workspace, and text-mismatched
sessions are rejected. Cancellation is persisted. `command_audit_events` records
preview, cancel, rejection, expiry, confirmation, execution, and failure events,
and `/api/workspaces/{workspace_id}/command-audit` exposes the workspace-scoped
trail. Audio is not stored.

Evidence: `tests/test_voice_commands.py` covers preview side-effect isolation,
confirmation, replay rejection, cancellation, stale text, expiry, and audit
reads. `frontend/browser-qualification.mjs` stubs speech recognition and verifies
preview followed by explicit confirmation. Frontend tests/build and the relevant
backend suite pass. Deployment and connector files were not changed.

## Consolidated Phase 0 batch — connector, voice safety, deployment, and UI integrity

This is the next large Phase 0 batch and supersedes stale historical defect
wording above where it conflicts with the live implementation:

- connector contracts for Atom, weather, FIRMS, and ReliefWeb are aligned across
  catalog, schema, dispatcher, configuration validation, and tests;
- browser voice commands require preview, explicit confirmation or cancellation,
  single-use expiring sessions, stale-session protection, and audit records;
- Docker, Debian, dependency parity, version sourcing, PID handling, migration,
  backup/restore, non-root execution, health checks, and CI qualification are
  implemented and statically qualified;
- source freshness/history is presented in the Sources UI, and analysis
  subsystem failures are surfaced instead of silently discarded;
- the authoritative archive manifest and roadmap/ledger records are refreshed.

Local evidence for the consolidated batch: 134 backend tests passed, frontend
unit tests and production/PWA build passed, Python compilation passed,
deployment qualification passed, database migrate/backup/restore tests passed,
and `git diff --check` passed. GitHub Actions run 214 passed every qualification
stage: browser, accessibility/PWA, deployment, migration/backup/restore,
archive, backend, API smoke, Debian packaging/install smoke, and Docker runtime
smoke. This consolidated batch is CLOSED. G0 remains open only for separate
Phase 0 items not included in this batch; Phase 1 remains locked.
