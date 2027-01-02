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
- [ANDROID_SELF_CONTAINED.md](ANDROID_SELF_CONTAINED.md) — standalone Android implementation requirements; server connectivity is optional.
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

- [LIVE_SPATIAL_PLANNING_AND_ROUTING.md](LIVE_SPATIAL_PLANNING_AND_ROUTING.md) — structured spatial translation, free routing backends, route-aware overlays, live updates, field operations, and safety boundaries.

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
sudo apt install ./synoptic_0.2.0_$(dpkg --print-architecture).deb
synoptic
~~~

Synoptic stores its local SQLite database under
`~/.local/share/synoptic/synoptic.db`. The launcher starts the same local API
used by the headless deployment and opens the bundled GUI in an application
window when Chromium or Google Chrome is available, otherwise in the default
browser. The exact GUI target is documented in
[docs/design/SYNOPTIC_UI_REFERENCE.md](docs/design/SYNOPTIC_UI_REFERENCE.md).

The Debian package is architecture-specific because it vendors the locked
Python runtime dependencies. It is built with `SOURCE_DATE_EPOCH` metadata
normalisation and rejects `DEB_ARCH=all`. The launcher uses an atomic PID file,
`flock`, and `/proc` start-time verification so stale or reused PIDs cannot be
treated as a running Synoptic server.

### Database migration and backups

Container startup runs the schema migration command before serving requests.
For a desktop or manually managed installation, use the same deterministic
command explicitly:

~~~bash
python scripts/manage_database.py migrate "$SYNOPTIC_DATABASE"
python scripts/manage_database.py backup "$SYNOPTIC_DATABASE" ./synoptic-backup.db
python scripts/manage_database.py restore ./synoptic-backup.db "$SYNOPTIC_DATABASE" --force
~~~

Backups and restores are integrity-checked and use a temporary file followed by
an atomic replacement. The Docker and Debian deployment paths use the same
locked runtime/document dependency set from `requirements.lock`.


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
