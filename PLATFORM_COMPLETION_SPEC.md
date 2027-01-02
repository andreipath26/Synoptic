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

Live spatial planning and routing must add:

- structured extraction of coordinates, named places, facilities, hazards, and route segments from unstructured source material;
- explicit Nominatim-compatible geocoding with candidate status and provenance;
- independent verification before a geocoder candidate is treated as confirmed;
- OSRM-compatible route calculation with self-hosted Valhalla/GraphHopper/OSRM options;
- route geometry, distance, duration, steps, legs, and alternatives;
- overlays for closures, roadblocks, hazards, public incidents, services, health, weather, communications, and humanitarian access;
- route-segment comparison and explanation of inclusion/exclusion;
- live route-change updates and cited situational-awareness briefs;
- offline route packs, low-bandwidth synchronization, check-ins, and private team coordination in the field roadmap.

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