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

## 24. Live spatial planning and routing

Synoptic will include live spatial planning and route-awareness as a general-purpose capability for field work, journalism, humanitarian movement, emergency response, travel awareness, and research.

The system must translate unstructured media and data into structured spatial objects before using them for planning:

1. extract place names, explicit coordinates, route segments, facilities, hazards, and service references from text, documents, images, transcripts, and field reports;
2. retain the original text/media, locator, timestamp, source, and transformation;
3. geocode named locations through an explicit free Nominatim-compatible operation or a self-hosted geocoder;
4. mark geocoder results as candidates until independently verified;
5. preserve uncertainty and geographic precision;
6. pass verified or explicitly accepted coordinates into an open routing graph;
7. overlay source-backed road closures, hazards, water, medical facilities, shelters, aid points, communications, fuel, and other operational layers;
8. calculate and compare information-based route options;
9. show why a route was included, excluded, or flagged;
10. refresh route awareness as new observations arrive.

The default routing adapter will support free OSRM-compatible services and self-hosted OSRM, GraphHopper, or Valhalla-compatible deployments. Synoptic must never present a straight-line distance or an unverified geocoder candidate as a navigable or safe route.

The feature includes persisted movement plans, route geometry, distance and duration, alternate routes, live awareness overlays, route-change updates, cited briefs, and eventually offline route packs, check-ins, low-bandwidth synchronization, and private team coordination.

This remains a situational-awareness and decision-support capability. It does not provide target selection, combat-route optimization, weapons guidance, engagement advice, or battlefield command and control.

## 23. Comparable products and capabilities to study

Synoptic should study adjacent products for proven ingestion, monitoring, research, archival, and dashboard patterns. These products are references and integration ideas—not a change to Synoptic's general-purpose scope. Synoptic remains a user-defined information aggregation, monitoring, research, and evidence workspace rather than a conflict-only dashboard.

### 23.1 Continuous monitoring and change detection — Follow Mode

#### changedetection.io and urlwatch

Self-hosted tools focused specifically on watching webpages, JSON endpoints, and sitemaps for visual or text differences. They can notify users when monitored content changes.

Potential lessons for Synoptic:

- page and endpoint watch definitions;
- text-difference and visual-difference detection;
- sitemap monitoring;
- per-watch schedules and thresholds;
- change snapshots and before/after comparison;
- alert suppression and acknowledgement;
- source health and last-success metadata.

#### FreshRSS / Miniflux with RSSHub / RSS-Bridge

This is the standard self-hosted feed aggregation pattern: RSS readers such as FreshRSS or Miniflux collect normalized feeds, while RSSHub and RSS-Bridge turn websites, social channels, and other non-RSS sources into feeds.

Potential lessons for Synoptic:

- broad RSS and Atom ingestion;
- feed normalization and deduplication;
- user-controlled subscriptions;
- conversion of non-RSS sources into normalized feed records;
- per-source refresh intervals and failure reporting;
- keeping feed items linked to their original URLs;
- self-hosted operation with no mandatory paid data provider.

#### Glance

A lightweight, self-hosted personal dashboard that aggregates RSS feeds, subreddit threads, Hacker News, GitHub releases, and videos into configurable panels.

Potential lessons for Synoptic:

- low-resource deployment;
- configurable dashboard panels;
- multiple source types in one view;
- video and community-source widgets;
- simple configuration that remains usable on a small server;
- useful defaults without forcing one fixed information domain.

#### Huginn

An open-source agent system similar to self-hosted Zapier or IFTTT. It scrapes websites, monitors events, transforms data, and routes updates between agents.

Potential lessons for Synoptic:

- composable monitoring agents;
- event-triggered workflows;
- extraction and transformation steps;
- routing events to another workflow or destination;
- user-defined automation chains;
- explicit visibility into what triggered an action.

#### Where Synoptic differs

These tools generally stop at delivery: they show a feed, a panel, an event, or a page difference. Synoptic must go further by providing:

- structured evidence linking;
- preserved raw observations and provenance;
- contradiction tracking;
- confidence and uncertainty handling;
- entity and relationship context;
- research workspaces;
- incident chronology;
- user-defined Follow, Research, Incident, Field, and Idea workflows;
- deterministic, inspectable processing before optional model assistance.

### 23.2 Investigative and intelligence platforms — Research and Incident Modes

#### OpenCTI and MISP

Heavyweight open-source platforms for cyber threat intelligence. OpenCTI in particular shares several patterns relevant to Synoptic: connectors, entity relationships, timelines, confidence scores, provenance, and structured intelligence objects. These platforms are tightly coupled to cybersecurity and commonly require heavier infrastructure such as Elasticsearch, Redis, and RabbitMQ.

Potential lessons for Synoptic:

- connector lifecycle management;
- typed entities and relationships;
- confidence and provenance fields;
- observable timelines;
- structured object linking;
- import/export contracts;
- explicit source and evidence references.

Synoptic should not copy the cybersecurity-only scope or heavyweight infrastructure requirement. Its baseline should remain general-purpose, lightweight, SQLite-first, and capable of running without paid services.

#### OCCRP Aleph

An open-source investigative data platform for journalists. It is designed to ingest large document dumps, PDFs, and datasets, extract entities, and map relationships.

Potential lessons for Synoptic:

- document-dump ingestion;
- PDF and dataset processing;
- entity extraction;
- relationship discovery;
- cross-document search;
- source-preserving investigative workflows;
- handling large evidence collections.

#### Maltego

A commercial/community tool with strong entity-relationship graphing and OSINT transforms. It is focused on graph pivoting and transformation-based investigation rather than continuous general-purpose monitoring.

Potential lessons for Synoptic:

- graph pivots from one entity to related entities;
- transform-style source discovery;
- visual relationship exploration;
- keeping each pivot tied to a source and transformation result.

#### Where Synoptic differs

These tools are either domain-locked, graph-pivot focused, or heavy enterprise deployments designed primarily for static investigative collections. Synoptic should remain a lightweight, general-purpose SQLite workspace that supports everyday research, monitoring, incident tracking, and field use while still handling documents, datasets, entities, relationships, and timelines.

### 23.3 Local-first knowledge and AI research workspaces

#### Khoj

An open-source, self-hostable AI second brain that indexes local documents such as PDFs, Markdown, and notes, connects to local or remote language models, schedules web automations, and answers questions with citations.

Potential lessons for Synoptic:

- local document indexing;
- optional local-model integration;
- scheduled web automations;
- citation-oriented answers;
- self-hosted operation;
- keeping remote AI providers optional.

Synoptic must preserve its deterministic evidence layer. AI-generated answers should remain clearly separated from source material, extracted observations, and user-authored conclusions.

#### Karakeep (formerly Hoarder) and Wallabag

Self-hosted save-everything and archival tools for bookmarking URLs and preserving full webpage snapshots, PDFs, and images, with local search and optional AI tagging.

Potential lessons for Synoptic:

- URL capture;
- webpage archiving;
- PDF and image preservation;
- local search;
- saved-source collections;
- optional classification and tagging;
- preserving the original page alongside extracted content.

#### Logseq, Obsidian, and Anytype

Local-first personal knowledge-management tools that are strong for manual linking, PDF annotation, structured notes, and personal knowledge graphs. They generally lack automated ingestion pipelines, connector health monitoring, and broad source aggregation.

Potential lessons for Synoptic:

- manual notes and annotations;
- backlinks and bidirectional relationships;
- graph navigation;
- local ownership of workspace data;
- exportable files and portable workspaces;
- human-authored context around collected evidence.

#### Where Synoptic differs

PKM and retrieval-augmented-generation tools commonly make AI summaries or vector search the primary interface. Synoptic must instead enforce deterministic extraction, preserve raw evidence and provenance, and maintain a strict separation between:

- source material;
- parsed observations;
- evidence fragments;
- model-generated inference;
- user-authored claims and decisions.

AI can be added as an optional accelerator for summarization, extraction suggestions, clustering, translation, and question answering, but the free baseline must remain useful without a model or API key.

### 23.4 Commercial all-in-one platforms

#### Feedly — Threat Intelligence and Market Intelligence tiers

Feedly provides AI-powered deduplication, entity tracking, trend monitoring, and team briefings across web, RSS, and social sources. Its advanced intelligence capabilities are cloud-hosted and expensive compared with Synoptic's free-first self-hosted goal.

Potential lessons for Synoptic:

- topic and entity tracking;
- deduplication across many sources;
- trend views;
- team briefings;
- configurable intelligence feeds;
- source and topic prioritisation.

Synoptic should provide the core utility without requiring a subscription, while allowing users to configure paid providers or API keys when they choose.

#### Recorded Future, Dataminr, and Meltwater

Enterprise media, risk, and threat-monitoring platforms that combine multimodal ingestion, alerting, entity tracking, and intelligence workflows. Their pricing commonly starts at tens of thousands of dollars per year for enterprise deployments.

Potential lessons for Synoptic:

- multi-modal ingestion;
- event detection and alerting;
- entity and risk tracking;
- high-volume source processing;
- configurable briefings;
- workflow-oriented dashboards;
- source health and alert prioritisation.

Synoptic must not copy their cloud lock-in or pricing model. The intended baseline is a self-hosted, cross-platform, lightweight application that works with free public sources and user-provided data. Paid services and API keys should be optional enhancements, never prerequisites for the platform to function.

### 23.5 Product direction resulting from this comparison

The comparison reinforces the following design direction:

1. Borrow proven monitoring primitives: watches, schedules, diffs, snapshots, feed normalization, and alert acknowledgement.
2. Borrow proven intelligence primitives: typed entities, relationships, timelines, confidence, provenance, connectors, and import/export contracts.
3. Borrow proven local-first primitives: archives, annotations, backlinks, portable workspaces, local search, and optional local AI.
4. Borrow proven dashboard primitives: configurable panels, multiple modalities, source health, topic views, and user-defined layouts.
5. Keep Synoptic's differentiator: a general-purpose evidence workspace that joins continuous monitoring, research, incident chronology, field reporting, and user-defined information needs in one lightweight, inspectable system.
6. Preserve the free-first contract: thousands of public sources and user-provided sources should remain usable without mandatory payments, subscriptions, or API keys.
7. Preserve the provenance contract: every important observation should remain traceable to its original source, retrieval time, transformation, and evidence location.
