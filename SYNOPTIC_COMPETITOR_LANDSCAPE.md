# Synoptic — Comparable Products and Capability References

## 1. Continuous Monitoring & Change Detection ("Follow Mode")

- **changedetection.io and urlwatch:** Self-hosted tools focused specifically on watching webpages, JSON endpoints, and sitemaps for visual or text differences and sending alerts.
- **FreshRSS / Miniflux + RSSHub / RSS-Bridge:** A standard self-hosted stack for aggregating feeds and turning non-RSS websites or social channels into normalized feeds.
- **Glance:** A lightweight, self-hosted personal dashboard that aggregates RSS feeds, subreddit threads, Hacker News, GitHub releases, and videos into configurable panels.
- **Huginn:** An open-source agent system, similar to self-hosted Zapier or IFTTT, that scrapes websites, monitors events, and routes updates.

### Where Synoptic differs

These tools generally stop at delivery: they show a feed, panel, event, or page difference. Synoptic adds:

- structured evidence linking;
- contradiction tracking;
- provenance preservation;
- confidence and uncertainty handling;
- entity and relationship context;
- incident chronology;
- research workspaces;
- deterministic processing before optional model assistance.

## 2. Investigative & Intelligence Platforms ("Research & Incident Modes")

- **OpenCTI and MISP:** Heavyweight open-source platforms for cyber threat intelligence. OpenCTI shares Synoptic's emphasis on connectors, entity relationships, timelines, confidence scores, and provenance, but is tightly coupled to cybersecurity and commonly requires Elasticsearch, Redis, and RabbitMQ.
- **OCCRP Aleph:** An open-source investigative data platform for journalists to ingest large document dumps, PDFs, and datasets, extract entities, and map relationships.
- **Maltego:** A commercial/community platform with strong entity-relationship graphing and OSINT transforms. It focuses on graph pivoting rather than continuous general-purpose monitoring.

### Where Synoptic differs

These tools are either domain-locked, graph-pivot focused, or heavy enterprise deployments designed primarily for static investigative collections. Synoptic is intended to remain a lightweight, general-purpose SQLite workspace for everyday research, monitoring, incident tracking, and field use.

## 3. Local-First Knowledge & AI Research Workspaces

- **Khoj:** An open-source, self-hostable AI “second brain” that indexes local documents such as PDFs, Markdown, and notes, connects to local or remote language models, schedules web automations, and answers questions with citations.
- **Karakeep, formerly Hoarder, and Wallabag:** Self-hosted save-everything and archival tools for bookmarking URLs and preserving webpage snapshots, PDFs, and images with local search and optional AI tagging.
- **Logseq, Obsidian, and Anytype:** Local-first personal knowledge-management tools that are strong for manual linking, PDF annotation, structured notes, and personal knowledge graphs, but generally lack automated ingestion pipelines and source-health monitoring.

### Where Synoptic differs

PKM and retrieval-augmented-generation tools commonly make AI summaries or vector search the primary interface. Synoptic enforces deterministic extraction and separates:

- raw source material;
- parsed observations;
- evidence fragments;
- model-generated inference;
- user-authored claims and decisions.

AI remains optional. The free baseline must work without a model or API key.

## 4. Commercial All-in-One Platforms

- **Feedly — Threat Intelligence and Market Intelligence tiers:** Provides AI-powered deduplication, entity tracking, trend monitoring, and team briefings across web, RSS, and social sources, but advanced intelligence features are expensive and cloud-hosted.
- **Recorded Future, Dataminr, and Meltwater:** Enterprise media, risk, and threat-monitoring platforms that combine multimodal ingestion, alerting, entity tracking, and intelligence workflows. Enterprise deployments commonly cost tens of thousands of dollars per year.

### Where Synoptic differs

Synoptic should provide the core utility without requiring a subscription. It remains self-hosted, free-first, source-transparent, and usable with public sources and user-provided data. Paid services and API keys are optional enhancements, never prerequisites.

## 5. Design lessons for Synoptic

### Monitoring

- watch definitions;
- schedules and thresholds;
- text and visual diffs;
- structured endpoint monitoring;
- feed normalization;
- snapshots and before/after comparison;
- alert suppression and acknowledgement;
- source-health reporting.

### Intelligence

- typed entities;
- relationship graphs;
- connector lifecycle management;
- confidence and provenance;
- observable timelines;
- structured object linking;
- import/export contracts;
- source-backed relationships.

### Local-first research

- local document indexing;
- webpage and file archiving;
- annotations and backlinks;
- portable workspaces;
- local search;
- optional local AI;
- citation-oriented answers;
- explicit separation of evidence and inference.

### Dashboarding

- configurable panels;
- multiple modalities;
- topic and entity tracking;
- source-health views;
- trend charts;
- alert queues;
- user-defined layouts;
- usable defaults without a fixed domain.

## 6. Synoptic's resulting product position

Synoptic combines the strongest relevant patterns from these categories into one general-purpose system:

1. Continuous monitoring and change detection.
2. Broad free-first source aggregation.
3. Structured evidence and provenance.
4. Entity and relationship intelligence.
5. Contradiction and uncertainty tracking.
6. Research and incident workspaces.
7. Local-first archives and annotations.
8. Configurable dashboards.
9. Field and offline operation.
10. Optional local or paid AI and data providers.

Synoptic's differentiator is a lightweight, self-hostable evidence workspace that joins continuous monitoring, research, incident chronology, field reporting, and user-defined information needs without forcing users into a conflict-only, cybersecurity-only, or subscription-only product.

