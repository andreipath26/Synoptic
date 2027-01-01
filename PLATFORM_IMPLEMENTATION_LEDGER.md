# Synoptic implementation ledger

This ledger turns the repository documentation into an implementation checklist. The documentation is the authority for product scope. A capability is only marked complete when it is implemented, wired to real data, tested, and usable from the interface or documented API.

## Status vocabulary

- **Implemented** — working end to end with real data and tests.
- **Partial** — a real foundation exists, but the documented workflow is incomplete.
- **Planned** — documented requirement with no dependable implementation yet.

## Current platform baseline

| Area | Status | Current evidence |
|---|---|---|
| Free-first deployment | Implemented | Debian package, Docker files, headless FastAPI runtime |
| Workspace CRUD | Implemented | Workspace API and dashboard selection |
| RSS/Atom collection | Implemented | Feed connector, health, retries, provenance |
| Webpage collection | Implemented | Webpage connector and original links |
| GDELT/public JSON collection | Partial | Real connectors exist; generic format coverage is still expanding |
| Source catalog | Implemented | Curated catalog with family, role, access, and global metadata |
| Live source directories | Implemented | Public registry search and one-click source addition |
| Source health and ingestion runs | Implemented | Health, retries, scheduler state, failure history |
| Evidence-linked items | Partial | Original URLs and collection metadata exist; full modality evidence model is incomplete |
| Search | Partial | Deterministic workspace search exists; universal modality search is not complete |
| Research packet | Partial | Evidence packet exists; full claims, annotations, contradictions, and reports are not complete |
| Dashboard modes | Partial | Command Center, Research Desk, Modular World View, Sources are real; deeper mode workflows remain |

## Full documented scope

### A. Universal source and ingestion system

- [ ] RSS and Atom
- [ ] HTML pages and webpage change monitoring
- [ ] JSON and JSON-LD
- [ ] XML and CAP alerts
- [ ] CSV and spreadsheet feeds
- [ ] Sitemaps and pagination traversal
- [ ] Press releases, documentation, blogs, newsletters, and public forums
- [ ] YouTube/Vimeo/public video metadata
- [ ] Captions and transcript segments
- [ ] Local speech-to-text
- [ ] Podcasts, radio, and public audio
- [ ] Image pages, galleries, screenshots, and OCR
- [ ] PDF, office documents, Markdown, archives, spreadsheets, and presentations
- [ ] GitHub/GitLab/Forgejo repositories and events
- [ ] Public social/federated sources through permitted access
- [ ] Webhooks, calendars, tasks, observability systems, and custom scripts
- [ ] Local folders, mounted folders, bookmarks, notes, emails, and user submissions
- [ ] Live audio/video/telemetry streams with time-windowed observations
- [ ] Common connector contract with raw payload, schema, provenance, health, licensing, and deletion behavior
- [ ] Plugin SDK and connector manifest

### B. Follow, research, incident, field, and idea workflows

- [ ] Follow configurations with topics, entities, locations, rules, languages, schedules, alerts, and retention
- [ ] Research projects with questions, evidence, annotations, claims, hypotheses, tasks, and reports
- [ ] Incident lifecycle with first report, chronology, status, corroboration, contradiction, and archive
- [ ] Field mode for low-bandwidth and emergency use
- [ ] Idea mode for concepts, arguments, proposals, standards, and terminology evolution
- [ ] Shared evidence between all modes without duplicate collection

### C. Evidence, verification, and knowledge graph

- [ ] Exact evidence locations: URL, page, slide, sheet range, timestamp, API record, commit, image region, file location
- [ ] Source text versus extraction, inference, model output, and user note labels
- [ ] Claim objects and claim-to-evidence links
- [ ] Corroboration and contradiction records
- [ ] Source history, content changes, supersession, and staleness
- [ ] People, organisations, companies, products, technologies, places, incidents, events, ideas, documents, media, projects, repositories, and research questions
- [ ] Aliases, translations, disambiguation, confidence, historical relationships, and user corrections
- [ ] Event clustering and incident suggestions
- [ ] Verification view with evidence explanation rather than opaque truth scores

### D. Search, analysis, and presentation

- [ ] Universal search over every supported modality
- [ ] Boolean, phrase, entity, semantic, date, location, language, modality, evidence, and confidence filters
- [ ] Multilingual detection, aliases, translation provenance, and original/translated display
- [ ] Timelines, time series, activity, spikes, historical comparisons, and change points
- [ ] Source comparison, perspective comparison, framing, omissions, and source diversity controls
- [ ] Geographic extraction, geocoding, maps, geofences, affected areas, nearby source discovery, and route observations
- [ ] Cited Markdown, HTML, PDF, JSON, CSV, evidence bundles, public dashboards, and recurring briefings

### E. Field, emergency, and resilience

- [ ] CAP and national/local warning feeds
- [ ] Hazard, road, bridge, border, service, shelter, medical, water, food, power, and communications layers
- [ ] Route and area awareness with source age, confidence, precision, and verification state
- [ ] Community reports with text, voice, media, location, approximate location, anonymity, delayed upload, and follow-up
- [ ] Offline maps, source lists, alerts, notes, local search, encrypted cache, queued uploads, and resumable sync
- [ ] Direct, proxy, SOCKS, VPN, Tor, relay, remote collector, and delayed synchronization routes where user-controlled
- [ ] Restriction/outage diagnosis and alternate authorized source resolution

### F. OSINT and public-record research

- [ ] Source and entity discovery across official, local, regional, academic, technical, public-record, social, and media sources
- [ ] Passive domain and infrastructure metadata
- [ ] Company, organisation, procurement, filings, regulatory, public contract, and public litigation research
- [ ] Image/video metadata, OCR, captions, keyframes, similarity, source history, and timestamped evidence
- [ ] Geospatial datasets, maps, imagery, transport, weather, infrastructure, and public event locations
- [ ] Explicit passive-only boundary for defensive infrastructure research

### G. Profiles, collaboration, and publishing

- [ ] Profile schema and composable profile packs
- [ ] Core profiles: Personal Awareness, Traveller, Journalist, OSINT Analyst, Researcher, Humanitarian Organisation, Emergency Management, Conflict Researcher, Critical Infrastructure, Cybersecurity Intelligence
- [ ] Field, emergency, public-safety, business, infrastructure, and specialist profile library
- [ ] Shared workspaces, roles, permissions, invitations, comments, assignments, review, version history, and audit history
- [ ] Deliberate publishing controls and private-by-default research

### H. Whistleblowing and secure submissions

- [ ] Anonymous, confidential, and identified submission modes
- [ ] Client-side or end-to-end encryption where possible
- [ ] Separate submission and recipient/reviewer services
- [ ] Secure follow-up with secret receipt/passphrase
- [ ] Encrypted attachments and chain of custody
- [ ] Reviewer triage, evidence inventory, claims, verification, publication decision, retention, and deletion state

### I. Interfaces and deployment

- [ ] REST API
- [ ] WebSocket/SSE updates
- [ ] CLI and Python client
- [ ] Webhooks and scheduled jobs
- [ ] MCP server
- [ ] Browser extension, bookmarklet, mobile share target, and screenshot capture
- [ ] Lightweight local and headless deployment
- [ ] Hardware/network self-assessment and adaptive presentation

## Required implementation order

1. Stabilise the common source and evidence contract.
2. Finish universal ingestion for documents, media, structured data, repositories, and local material.
3. Implement claims, annotations, verification, event clustering, and the knowledge graph.
4. Implement universal search, multilingual handling, timelines, and geospatial primitives.
5. Implement Follow, Research, Incident, Field, and Idea workflows on shared data.
6. Implement profiles and the field/emergency/offline/resilience layer.
7. Implement OSINT modules, reports, collaboration, API/CLI/MCP, and capture tools.
8. Implement isolated whistleblowing services and complete deployment qualification.

No later batch should be described as complete while an earlier dependency remains partial.

