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
