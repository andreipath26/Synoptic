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