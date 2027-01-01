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
23. browser and mobile capture;
24. CLI, API, MCP, and integrations;
25. desktop and mobile packaging;
26. public/private publishing;
27. source catalog and plugin ecosystem.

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

