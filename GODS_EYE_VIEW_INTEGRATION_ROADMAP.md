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