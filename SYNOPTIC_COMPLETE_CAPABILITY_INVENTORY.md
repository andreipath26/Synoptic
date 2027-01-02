# Synoptic — Complete Capability Inventory

## Purpose

This is the exhaustive target capability inventory for Synoptic, compiled from the repository's brainstorming, completion specification, capability map, OSINT specification, dashboard designs, source model, research model, field and emergency specifications, humanitarian movement-safety specification, whistleblowing specification, profile roadmap, and discovery requirements.

It describes what the platform will provide when the full roadmap is implemented. It is not a claim that every item is complete in the current build. Paid providers, external models, specialized hardware, and optional services are marked as optional. The free-first baseline must remain useful without them.

Synoptic is a general-purpose, user-defined information aggregation, monitoring, research, OSINT, evidence, and decision-support workspace. It is not limited to conflict news.

## 1. Product scope

Synoptic will let a user follow, research, monitor, map, compare, and report on:

- topics, fields, ideas, hypotheses, and research questions;
- people, organizations, companies, governments, agencies, and public groups;
- locations, regions, borders, routes, infrastructure, and areas;
- incidents, events, disasters, risks, hazards, and disruptions;
- public health, humanitarian, environmental, economic, scientific, technical, software, cybersecurity, government, and cultural subjects;
- journalism, investigations, field assignments, and public-interest cases;
- any user-defined combination of the above.

The system will provide one workspace for source aggregation, normalization, evidence preservation, search, analysis, alerts, maps, reports, field collection, offline operation, and optional AI assistance.

## 2. Workflow modes

### Follow Mode

- Create named follows for any topic, entity, area, field, idea, incident, or source set.
- Define scope, terms, quoted phrases, Boolean expressions, entities, locations, countries, languages, modalities, source families, observation types, schedules, thresholds, retention, and alert policies.
- Include and exclude terms.
- Automatically discover related sources.
- Monitor feeds, webpages, JSON endpoints, sitemaps, repositories, public datasets, videos, audio, social/federated sources, and user-provided material.
- Detect text, structured-data, and optional visual changes.
- Preserve before/after snapshots.
- Deduplicate repeated observations.
- Cluster related observations.
- Evaluate deterministic follow rules.
- Generate source-linked alerts.
- Explain why each alert fired.
- Acknowledge, dismiss, escalate, archive, and retain alerts.
- Send optional notifications through configured channels.
- Continue working locally if external notification services fail.

### Research Mode

- Create projects and research questions.
- Create hypotheses with status, confidence, notes, and evidence.
- Collect observations and documents.
- Search all indexed material.
- Extract and link entities, dates, locations, relationships, and claims.
- Link evidence to claims.
- Mark evidence as supporting, contradicting, neutral, direct, derived, contextual, or inferred.
- Compare sources, countries, languages, perspectives, and publication times.
- Annotate items, evidence, documents, images, maps, and claims.
- Create tasks, notes, chronologies, drafts, reports, and exports.
- Generate deterministic evidence packets with citations.
- Use optional local or remote AI for bounded assistance.
- Keep raw source material, parsed observations, model output, and user conclusions separate.

### Incident Mode

- Create incident records with title, description, status, assessment, dates, and locations.
- Support open, monitoring, resolved, and archived states.
- Maintain incident chronology and status history.
- Attach items, evidence, claims, sources, entities, locations, tasks, reports, and media.
- Identify first reports, latest updates, gaps, new developments, and superseded information.
- Detect related reports and incident clusters.
- Compare conflicting accounts.
- Record incident-specific corroboration and contradiction.
- Track affected infrastructure, services, and populations.
- Maintain incident map layers.
- Produce cited situation reports and briefings.
- Preserve uncertainty rather than forcing a definitive assessment.

### Field Mode

- Create field assignments and tracks.
- Record text reports, coordinates, times, status, evidence, photos, audio, video, and documents.
- Work offline and queue operations for later synchronization.
- Show pending, synchronized, failed, and conflicted operations.
- Compress and prioritize essential data.
- Use local maps and cached source material.
- Record check-ins, team status, and movement notes.
- Review local reports and create field briefs.
- Support accessible large-touch, high-contrast, low-bandwidth, and voice input modes.
- Distinguish reported, verified, inferred, and unknown information.

### Idea Mode

- Record concepts, definitions, assumptions, arguments, counterarguments, questions, terminology, and decisions.
- Link ideas to evidence, claims, sources, projects, incidents, and entities.
- Track revisions and competing interpretations.
- Identify unsupported assumptions.
- Turn ideas into follows, research questions, or hypotheses.
- Preserve the difference between an idea, hypothesis, claim, and observation.

### Shared workflow layer

All modes share workspaces, sources, observations, evidence, claims, annotations, entities, relationships, locations, events, timelines, tasks, alerts, reports, links, provenance, status history, exports, and backups.

## 3. Dashboard and interface

### Command Center

- Workspace navigation and global search.
- Tracked-topic, alert, live-source, and new-item counts.
- Evidence stream and event/alert queue.
- Key-development timeline.
- Source-health and ingestion/processing status.
- Filters for news, OSINT, government, social, documents, imagery, video, datasets, and other modalities.
- Incident, follow, and source summaries.
- Direct opening of original source pages.
- Evidence and provenance inspection.
- Time, country, language, modality, source, and confidence filters.

### Research Desk

- Project, question, hypothesis, and claim navigation.
- Working answer area.
- Evidence list and source inspector.
- Citation panel, timeline, notes, tasks, drafts, and exports.
- Entity and relationship context.
- Verification, contradiction, uncertainty, and provenance indicators.
- Direct links to source pages, files, and exact evidence locations.

### Modular World View

Configurable panels for:

- world, regional, and local event maps;
- live video, audio, and stream players;
- topic activity charts;
- source grids;
- global timelines;
- watchlists and alerts;
- incident lists;
- source health;
- follow activity;
- projects and tasks;
- data-quality indicators;
- weather, hazard, health, humanitarian, or environmental feeds;
- video, audio, image, document, dataset, and custom API panels.

Users can add, remove, resize, reorder, and configure widgets.

### Interaction contract

Every visible control will perform a real operation. Search, filters, source cards, evidence cards, alert controls, workflow controls, map markers, timeline events, widgets, exports, and settings will be wired to real services. Empty and degraded states will explain what is missing. Mock data will not be presented as live data.

## 4. Source aggregation

### Text and web

- RSS and Atom feeds.
- Webpages, article pages, press releases, documentation, blogs, newsletters, forums, public notices, government pages, institutional pages, sitemaps, JSON endpoints, JSON-LD, CAP feeds, HTML tables, user URLs, and archived pages.
- Text and structured-data change monitoring.
- Page snapshots and source history.

### Video and audio

- Public video pages, channels, playlists, livestream metadata, radio, podcasts, audio pages, and public streams.
- Captions, WebVTT, SRT, linked transcripts, local audio/video, optional local speech-to-text, timestamped transcript evidence, and optional ffmpeg keyframes.

### Images

- Public image pages, galleries, screenshots, image files, satellite/remote-sensing metadata, map imagery references, local OCR, image-region annotations, image provenance, and visual evidence references.

### Documents and files

- PDF, DOCX, ODT, Markdown, text, CSV, XLSX, PPTX, ZIP, TAR and compressed archives, ICS, JSON, XML, CAP, local folders, mounted folders, uploaded files, browser captures, and evidence packages.
- Bounded archive extraction.
- Page, paragraph, sheet, slide, row, column, byte, timestamp, JSON-path, and archive-member locators where available.

### Structured and machine sources

- Public JSON, CSV, XML, JSON-LD, CAP, CKAN and open-data catalogs.
- Scientific metadata APIs, research indexes, repository events, telemetry JSON, webhooks, calendar feeds, geospatial feeds, public hazards, custom endpoints, and optional authenticated APIs.

### Repository and technical sources

- GitHub, GitLab, Forgejo, and Gitea repositories and event streams.
- Release, issue, pull-request, commit, package, changelog, documentation, and public advisory monitoring where supported.
- Software ecosystem and project timelines.

### Social and federated sources

- Public social pages, public posts, public channels, federated feeds, forums, community threads, user-provided exports, and RSSHub/RSS-Bridge-style normalized feeds where technically available.
- Source terms, access status, deletion handling, and provenance remain visible.

### Live sources

- Live television, news, radio, web video, audio, webcam, telemetry, event, and public-alert sources.
- User-provided stream URLs.
- A live-source registry recording URL, source, modality, language, region, license/availability notes, health, last check, and failure reason.
- Playback, pause, volume, full-screen, source switch, and stream-error handling.

## 5. Automatic source discovery

When a user states what they want to follow or research, Synoptic will:

1. parse topics, entities, locations, time constraints, languages, modalities, and source preferences;
2. search direct public sources;
3. search public source catalogs and directories;
4. search public indexes and web services;
5. discover related sources from pages and feeds;
6. include user-provided material;
7. rank sources by relevance, geographic coverage, modality, freshness, accessibility, diversity, and health;
8. show the proposed source set;
9. collect from free sources first;
10. create a Follow, Research, Incident, Field, or Idea workspace.

First launch will create a useful World Now workspace with free global sources, important current events from multiple categories and countries, source health, live-source options, explanations, and controls to replace or add sources. The default will not be tied to a single country, provider, or broadcaster.

## 6. Global and multilingual coverage

- Publisher country, coverage country, region, language, script, geographic scope, and source-family metadata.
- Local, regional, national, international, and global source classification.
- Original-language preservation and translated text side by side.
- Translation metadata and optional local/remote translation.
- Country and language filters.
- Source-perspective comparison.
- Country-diversity indicators.
- Under-covered-region discovery.
- Source blocking, outage, and availability reporting.
- User-selected regional priorities.

The target is thousands of sources across all countries and regions, not one national source pool.

## 7. Free-first operation and optional providers

### Free baseline

- RSS/Atom.
- Public webpages.
- Public government, hazard, health, humanitarian, scientific, repository, and open-data sources.
- Public alerts and CAP feeds.
- Public repositories and metadata.
- User URLs and local files.
- Local database, local maps, caches, optional local models, and self-hosted services.
- Free/open APIs where available.

### Optional providers

Users may configure paid news, media monitoring, geospatial, imagery, threat-intelligence, translation, speech-to-text, language-model, notification, search, premium-feed, private-organizational, and authenticated APIs.

Providers will be optional, isolated, visible in configuration, removable, and labeled in provenance. No paid provider or API key is required for the free baseline.

## 8. Normalization, evidence, and provenance

### Normalized observation fields

- Stable ID, source ID, title, summary, URL or local file, publication time, collection time.
- Language, script, country, region, geographic scope, modality, observation type.
- Content hash, matched topics, raw-payload reference, normalization method, connector version, and source-health context.

### Evidence

- Direct quotes.
- Page, paragraph, line, character, byte, sheet, row, column, slide, frame, timestamp, image-region, archive-member, JSON-path, URL, and snapshot locators.
- Transformation, confidence, evidence role, origin, parent evidence, creator, and model metadata.

### Provenance graph

Users will be able to trace where an observation came from, when it was collected, how it was transformed, which raw payload supports it, which evidence supports a claim, which reports cite it, which model produced an interpretation, who annotated it, and whether the source changed or disappeared.

## 9. Deduplication, clustering, and event detection

- URL and content hashing.
- Duplicate and near-duplicate detection.
- Story and incident clustering.
- Source convergence and source-family concentration.
- New development detection.
- Repost versus independent corroboration indicators.
- Item supersession and version history.
- Source-count and source-diversity display.
- Incident suggestions from item patterns.

## 10. Search and universal query

- Full-text search.
- Quoted phrases and AND/OR expressions.
- Source, publisher-country, coverage-country, language, region, modality, observation-type, date, freshness, confidence, evidence, entity, location, radius, incident, workflow, source-health, file-type, claim-status, verification-status, and alert-status filters.
- Saved searches.
- Search across local and remote material, evidence, claims, documents, maps, and linked workflows.

## 11. Knowledge graph and entity intelligence

Entities will include people, organizations, companies, governments, agencies, public groups, locations, countries, regions, infrastructure, products, software, domains, public technical identifiers, documents, events, incidents, claims, sources, and evidence.

Capabilities:

- entity extraction, alias normalization, canonical names, stable IDs, and manual correction;
- relationship extraction and source-backed relationship evidence;
- confidence and provenance;
- graph browsing and pivots;
- entity timelines and activity summaries;
- co-occurrence and source-diversity analysis;
- entity watchlists and change alerts;
- graph export and annotations.

## 12. Geospatial intelligence

### Extraction and mapping

- Place extraction and normalization.
- Alternate names, transliterations, country/region codes, coordinates, resolution method, provenance, and confidence.
- Map markers, event/incident/source/field/hazard/infrastructure layers.
- Time and source filters, radius queries, local map packs, user annotations, and map exports.
- Marker-to-observation, evidence, and source inspection.

### Area awareness

For a point or area, show source-backed recent incidents, hazards, infrastructure disruption, road reports, emergency notices, health alerts, environmental change, humanitarian information, field reports, freshness, and uncertainty.

### Route awareness

For a user-provided route or route segments:

- identify nearby indexed observations;
- show relevant reports by distance and time;
- identify reported roadblocks, closures, hazards, incidents, infrastructure disruption, public armed-presence reports, weather, health, environmental, and humanitarian alerts;
- compare route segments;
- show alternatives when a routing provider is configured;
- create a cited route-awareness brief;
- create offline route packs;
- issue route-change alerts.

This is decision support, not a targeting, weapons, combat, or guaranteed-safe-route system.

## 13. Time, chronology, and change detection

- Global, project, entity, area, and incident timelines.
- Incident chronology and status history.
- Publication and collection time.
- Hour/day/week/month aggregation.
- Observation, source, and country deltas.
- Change-point flags.
- First-seen and last-seen tracking.
- Source update history.
- Webpage and JSON before/after comparison.
- Supersession and event-sequence reconstruction.
- Stale-source and information-gap detection.
- Time-zone normalization and timestamp uncertainty.

## 14. Source comparison and verification

- Compare accounts of one event.
- Show independent-source counts and source-family concentration.
- Compare publisher countries, languages, perspectives, and publication times.
- Mark claims supported, contradicted, mixed, or unresolved.
- Show reliability signals separately from factual certainty.
- Show source health, missing sources, blocked sources, and stale information.
- Explain ranking and relevance.
- Preserve minority and conflicting accounts.
- Let users choose ranking priorities.
- Label model summaries and inferences.

## 15. OSINT capabilities

### Collection and discovery

- Public web search, source catalogs, open-data portals, government sources, scientific sources, repositories, public media, documents, user material, related-source discovery, source health, snapshots, and archival references.

### Identity and organization research

- Public name and alias research.
- Organization, company, institutional, leadership, affiliation, ownership, procurement, contract, location, filing, and announcement research where available.
- Source-backed identity notes, timelines, relationship discovery, and graph pivots.

### Domain and infrastructure OSINT

Where lawfully available from public sources:

- domain, DNS, certificate, hosting, public technology, public code, package, advisory, historical infrastructure, and passive observation research.
- No exploitation, unauthorized access, or intrusion.

### Social and community OSINT

- Public posts, pages, channels, forums, community discussions, exports, feed bridges, author/entity associations, timelines, provenance, and deletion status.

### Image and video OSINT

- Metadata, captions, transcripts, timestamps, keyframes, OCR, image regions, visual comparison, frame references, source history, and optional similarity analysis.

### Document and public-record research

- Large document collections, PDFs, office files, spreadsheets, presentations, archives, entity/date extraction, full-text search, relationships, page citations, evidence packages, and exports.

### Repository and technical OSINT

- Repository activity, releases, commits, issues, packages, dependencies, documentation changes, software timelines, vulnerabilities, public advisories, and technical entity graphs.

### Narrative and manipulation analysis

- Repeated narratives, source-family concentration, timing patterns, contradictions, unattributed claims, provenance gaps, recycled media, translation/transcription uncertainty, and evidence gaps.
- Indicators are shown; the system does not automatically declare a person or source malicious.

### Restricted-source boundary

The platform may organize lawful user-provided or legally available material about restricted sources, but does not require unauthorized access, credential theft, exploitation, or intrusion.

## 16. Reports, exports, and publishing

- Deterministic evidence packets.
- Research reports, incident briefings, field briefs, source-comparison reports, situation reports, executive summaries, technical reports, investigations, and route-awareness briefs.
- JSON, CSV, Markdown, HTML, and PDF exports.
- Citations, claim/evidence tables, map exports, graph exports, drafts, review, version history, controlled publishing, public/private modes, redaction, and reproducible generation.

## 17. Local and optional AI

### Optional tasks

- Summarization, translation, classification, entity and relationship suggestions, clustering, query expansion, source-discovery suggestions, document Q&A, transcript cleanup, report drafting, terminology normalization, anomaly explanation, hypothesis generation, and voice-command interpretation.

### Model choices

- Small local CPU-first models.
- Optional GPU models.
- Local embeddings, OCR, speech-to-text, and translation.
- Remote models only when configured by the user.

### Boundaries

- Deterministic connectors remain authoritative.
- Raw source material remains available.
- Model output is labeled and cited where appropriate.
- Unsupported conclusions are not silently stored as facts.
- Users can disable AI entirely.
- No model or API key is required for the free baseline.

## 18. Voice and conversational control

- Voice dictation into search, notes, and reports.
- Spoken commands to open modes and workspaces.
- Spoken follow creation, alert review, incident updates, field-report creation, route-awareness requests, source playback, and briefing requests.
- Confirmation before destructive or externally visible actions.
- Transcript display and correction.
- Text fallback for every voice operation.
- Local speech recognition where available and optional remote speech services.

## 19. Field, emergency, and humanitarian capabilities

### Emergency information

- Emergency alerts, disasters, weather, seismic/volcanic, flood, wildfire, infrastructure, public health, humanitarian, shelter/service, evacuation, closure, emergency-contact, and local-language information.
- Freshness, uncertainty, and source status.

### Humanitarian movement awareness

- Movement profiles and routes.
- Roadblocks, closures, incidents, public armed-presence reports, infrastructure/service disruption, health/environmental/weather context, restrictions, route changes, alternatives, check-ins, team/convoy status, offline packs, low-bandwidth updates, multilingual briefs, field reports, and incident logging.

### Safety boundary

These functions provide situational awareness and decision support. They do not select targets, provide weapons guidance, plan attacks, execute combat, promise safety, or require unauthorized access.

## 20. Profiles

Users will be able to choose, combine, edit, export, and share configuration profiles for:

- personal and community monitoring;
- local emergency awareness;
- travel and movement awareness;
- journalism;
- investigative research;
- academic/scientific research;
- public-record research;
- fact-checking;
- humanitarian movement;
- disaster response;
- emergency coordination;
- public-health response;
- relief logistics;
- field reporting;
- public safety;
- government and municipal monitoring;
- infrastructure and transport;
- cyber-threat intelligence using public sources;
- software and vulnerability monitoring;
- supply-chain and geopolitical risk;
- business continuity;
- environment and climate;
- economics and markets;
- agriculture and food security;
- energy;
- geospatial research;
- education, culture, and events;
- any custom field.

Profiles are configuration packs, not product limitations.

## 21. Data categories and source scale

The completed system will target thousands of sources across disaster, environment, public health, humanitarian, government, economics, science, research, cybersecurity, software, geospatial, knowledge, events, news, media, public safety, transport, energy, agriculture, education, culture, local communities, and user-provided private sources.

It will discover and ingest from open-data registries, CKAN portals, humanitarian datasets, government portals, scientific repositories, scholarly metadata, knowledge graphs, dataset repositories, model/dataset hubs, repository platforms, feed directories, feed bridges, public indexes, and user-created directories.

The goal is many independent source families, not dependence on one API.

## 22. Offline, low-bandwidth, and resilience

- SQLite-first local storage.
- Self-contained local operation.
- Headless server operation.
- No mandatory control plane or cloud account.
- Offline reading of collected material.
- Durable queued operations and field reports.
- Local maps and caches.
- Resumable and conflict-aware synchronization.
- Delta synchronization and compressed payloads.
- Essential-data prioritization and delayed media.
- Intermittent connectivity handling.
- LAN synchronization where configured.
- Import/export bundles and removable-storage backup.
- Retry and failure reporting.
- Read-only emergency mode when storage is constrained.
- Automatic assessment of CPU, RAM, storage, network, browser, codecs, optional packages, and local models.
- Honest capability degradation instead of hidden failure.

## 23. Notifications and automation

- Scheduled collection and source refresh.
- Follow evaluation and change detection.
- Alert generation and acknowledgement workflows.
- Incident updates and report generation.
- Source-health checks.
- Backup and retention jobs.
- Offline queue replay.
- Webhook delivery.
- Email or messaging notifications when configured.
- Task and calendar actions.
- Export generation.
- User-defined event chains inspired by self-hosted automation systems.
- Trigger, input, output, error, and execution history for every automation.

## 24. Personal data and capture

- Local files, watched folders, mounted folders, browser capture, bookmarks, notes, email exports/configured mail, calendars, personal RSS, personal APIs, webhooks, field devices, voice notes, photos, videos, user reports, and secure submissions.
- User control over import, storage, indexing, sharing, deletion, and export.

## 25. Whistleblowing and secure tip-line mode

- Anonymous, confidential, and identified submissions.
- Text, documents, images, video, audio, structured forms, follow-up, and optional secure access codes.
- Isolated submission service.
- Encrypted transport and at-rest encryption.
- Minimal metadata.
- Separate reviewer access.
- Configurable retention and secure deletion.
- Access audit and evidence-integrity checks.
- Secure follow-up, reviewer assignment, redaction, publication review, and backup/recovery controls.
- Optional separation of submitter identity from the research workspace.
- No automatic AI exposure of identity, publication, or high-impact determination.

## 26. Collaboration and publishing controls

- Multi-user workspaces.
- Roles, permissions, membership, reviewer assignment, comments, annotations, shared evidence, tasks, review, version history, audit history, controlled publishing, public/private boundaries, redaction, export permissions, source-access permissions, organization profiles, team briefings, public reports, and integrity-checked evidence packages.

## 27. Security, privacy, and governance

- Local data ownership.
- Explicit provider configuration.
- API-key storage and rotation.
- Secret isolation.
- Authentication and authorization for non-local deployments.
- Audit logs.
- Optional backup encryption.
- Retention, deletion, export, and private-source controls.
- Connector sandboxing where practical.
- Safe handling of untrusted documents.
- Bounded archive extraction.
- Size limits, timeouts, retries, rate-limit awareness, source terms, license notes, origin labels, transformation labels, and blocked-source reporting.
- No hidden editorial censorship of user-selected research.
- Security, source terms, access controls, and privacy protections remain separate from editorial ranking.

## 28. Accessibility and internationalization

- Multilingual interface and source collection.
- Unicode and non-Latin scripts.
- Original-language preservation and translated text.
- Screen-reader support.
- Keyboard navigation.
- High contrast.
- Compact low-bandwidth mode.
- Large-touch field mode.
- Reduced motion.
- Captions and transcripts.
- Voice input/output where configured.
- Locale-aware dates, times, and time zones.
- Country and language filters.

## 29. API, CLI, MCP, and interoperability

- REST API and OpenAPI.
- Command-line interface and structured command interpreter.
- JSON/CSV endpoints.
- Webhook ingestion and delivery.
- Automation hooks.
- MCP-compatible tools where implemented.
- Connector interfaces and plugin SDK.
- Import/export bundles.
- Backup/restore commands.
- Health and metrics endpoints.
- Headless operation.
- Browser and PWA clients.
- Future native mobile clients using the same local data contracts.

## 30. Deployment and packaging

- Debian package.
- Docker image and Docker Compose.
- Python application.
- Headless service.
- Local desktop service.
- Browser-accessible local application.
- PWA.
- Future self-contained Android implementation.
- Guided or one-command installation.
- Automatic environment assessment.
- SQLite by default, PostgreSQL optionally.
- Optional supporting services only when needed.
- Persistent data directory.
- Health checks, logs, diagnostics, upgrades, migrations, backup, restore, and offline installation paths.

## 31. Administration and observability

Administrators will inspect source status, last success, failure, retries, latency, item counts, ingestion runs, processing queues, offline queues, alerts, storage, database health, connector health, API health, workers, models/providers, network availability, caches, backups, audit events, and configuration changes.

Users will see honest degraded states instead of silent empty dashboards.

## 32. Backup, recovery, and portability

- Database and raw-payload backup.
- Evidence-package, workspace, source-configuration, report, map, and graph export.
- Restore validation.
- Versioned migrations.
- Disaster recovery procedures.
- Optional encrypted backups.
- Portable workspace bundles.
- Offline transfer between installations.

## 33. What Synoptic will not be

Synoptic will not be:

- a conflict-only news dashboard;
- a single-provider reader;
- a paid-data subscription wall;
- cloud-only software;
- a black-box AI answer engine;
- a tactical combat or targeting system;
- a weapons-control system;
- an intrusion or exploitation framework;
- a replacement for professional emergency, medical, legal, or security judgment;
- a guarantee that a source or route is safe;
- a system that silently suppresses user-selected research;
- a system that presents speculation as fact;
- a decorative dashboard filled with mock data.

## 34. Complete success condition

The roadmap is complete when a user can install Synoptic on an ordinary computer or free/low-cost headless server, start it without paid data, immediately see useful global and local information, define any subject or area to follow, have the platform discover and aggregate diverse sources, inspect original material and evidence, research claims and incidents, compare perspectives, map relevant observations, operate with intermittent connectivity, create field reports, generate cited briefings, optionally add providers or local models, and retain full ownership of the workspace.

The system must remain useful when every paid provider is disabled, every remote model is disabled, one major source fails, the network is slow, only local files are available, the user works from a headless server, or the user needs a general research workspace rather than a conflict dashboard.

