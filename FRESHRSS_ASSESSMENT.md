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