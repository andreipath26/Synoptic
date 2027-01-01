# Synoptic Capability Map and Product Pillars

This document consolidates the additional capabilities required to make Synoptic a complete information, research, monitoring, verification, and publishing platform.

Synoptic must not stop at collecting feeds. It should help users discover information, understand relationships, verify claims, collaborate, take action, and publish defensible results.

## 1. Knowledge graph

Synoptic should connect:

- people;
- organisations;
- companies;
- products;
- technologies;
- places;
- countries;
- incidents;
- events;
- ideas;
- documents;
- videos;
- audio;
- images;
- claims;
- sources;
- projects;
- repositories;
- research questions.

The graph should support:

- entity pages;
- relationships;
- aliases;
- historical changes;
- source-backed relationships;
- confidence;
- relationship timelines;
- user corrections;
- graph visualisation;
- search and filtering.

No relationship should be presented as fact without evidence or a clear indication that it is inferred.

## 2. Event and incident engine

Synoptic should detect when multiple observations describe the same event.

The event engine should:

- cluster related observations;
- identify first reports;
- track updates;
- maintain chronology;
- detect changes in status;
- identify affected entities and locations;
- record source agreement and disagreement;
- attach evidence;
- identify stale or superseded claims;
- create an incident workspace when requested;
- close or archive incidents without destroying history.

An event may be created automatically as a suggestion, but users must control whether it becomes a formal incident.

## 3. Verification system

Every important item, claim, and event should have a verification view.

The verification view should show:

- original source;
- publication time;
- collection time;
- source type;
- first known appearance;
- related sources;
- corroborating sources;
- contradicting sources;
- source history;
- content changes;
- evidence location;
- confidence;
- uncertainty;
- reviewer notes;
- whether the claim is extracted, inferred, user-entered, or unresolved.

Verification must not be reduced to a simplistic numerical score. The evidence behind the assessment matters more than a single label.

## 4. Automatic source discovery

Synoptic should discover sources from a user's natural-language request.

The discovery process should:

1. parse the user's intent;
2. extract topics, entities, locations, dates, and relationships;
3. expand terminology and aliases;
4. identify relevant source classes;
5. search public catalogs and direct source links;
6. discover RSS, Atom, JSON, sitemaps, channels, podcasts, repositories, papers, datasets, and official pages;
7. score source candidates;
8. recommend or automatically add high-confidence sources;
9. show why each source was chosen;
10. allow the user to approve, remove, or replace sources.

The system must never silently add an unknown paid provider or hide source limitations.

## 5. Rules and automation engine

Users should be able to define rules in plain language or an advanced rule editor.

Examples:

- alert me when this company is mentioned;
- ignore these sources;
- notify me when this page changes;
- create an incident when three independent sources report the same event;
- alert me when a tracked topic appears in a video transcript;
- generate a daily briefing;
- save all items mentioning this entity;
- send high-priority items to a webhook;
- open a research task when a claim is contradicted;
- pause alerts during a defined time period;
- escalate an item if it remains unresolved.

Rules should support:

- keyword and phrase matching;
- Boolean logic;
- entity matching;
- location matching;
- source matching;
- modality matching;
- time windows;
- event thresholds;
- confidence thresholds;
- inclusion and exclusion rules;
- actions;
- schedules;
- user feedback.

Automation must be observable. Every triggered rule should show what caused it and what action was taken.

## 6. Research workspace

A research workspace should include:

- research questions;
- source inbox;
- saved evidence;
- notes;
- annotations;
- claims;
- hypotheses;
- timelines;
- entities;
- relationships;
- contradictions;
- tasks;
- review states;
- citations;
- report drafts;
- exports.

Research workspaces should support both manual and assisted research. AI can help with discovery, extraction, transcription, comparison, and drafting, but the original material remains authoritative.

## 7. Collaboration

Synoptic should support individual and team work.

Collaboration features should include:

- shared workspaces;
- roles and permissions;
- workspace invitations;
- reviewer assignments;
- comments;
- mentions;
- evidence review;
- claim approval;
- report approval;
- task assignments;
- activity history;
- version history;
- audit logs;
- private notes;
- publication permissions.

Suggested roles:

- owner;
- administrator;
- researcher;
- reviewer;
- contributor;
- viewer;
- source recipient;
- external guest.

Sensitive whistleblowing workspaces require stricter roles and isolated tenant boundaries.

## 8. Reports and publishing

Users should be able to produce:

- Markdown reports;
- HTML reports;
- PDF reports;
- briefing documents;
- timelines;
- evidence bundles;
- source lists;
- annotated documents;
- JSON exports;
- CSV exports;
- public dashboards;
- private briefings;
- recurring digests;
- machine-readable feeds.

Publishing must be deliberate. Nothing from a private workspace or whistleblowing case should become public automatically.

Reports should preserve:

- citations;
- evidence links;
- timestamps;
- source identity;
- confidence;
- uncertainty;
- generated-content labels;
- revision history.

## 9. Offline and intermittent connectivity

Synoptic should work when connectivity is unreliable or restricted.

Required capabilities:

- local cache;
- offline search;
- offline annotations;
- local timelines;
- encrypted exports;
- delayed synchronisation;
- queued uploads;
- remote collectors;
- resumable transfers;
- source staleness indicators;
- conflict resolution;
- local-only workspaces.

The user must be able to continue researching with already-collected material even when every external source is unavailable.

## 10. Plugin ecosystem

Synoptic should have a documented plugin interface.

Plugins may provide:

- source connectors;
- media processors;
- document parsers;
- OCR engines;
- speech-to-text engines;
- entity extractors;
- enrichment services;
- local models;
- external providers;
- alert destinations;
- dashboard widgets;
- export formats;
- automation actions;
- visualisations;
- command-line tools.

Plugins must declare:

- permissions;
- network access;
- files accessed;
- credentials required;
- data retained;
- output types;
- licensing;
- version compatibility.

Users must be able to disable, remove, and inspect plugins.

## 11. Personal data sources

Synoptic should support user-controlled personal sources:

- browser bookmarks;
- browser extension captures;
- email;
- newsletters;
- calendars;
- notes;
- local folders;
- saved files;
- task systems;
- chat exports;
- reading lists;
- personal databases;
- command-line imports.

Personal sources must remain private by default and must not be sent to external AI providers without explicit configuration.

## 12. Local AI

AI must remain optional.

Synoptic should support local models for:

- summarisation;
- classification;
- embeddings;
- entity extraction;
- OCR;
- translation;
- transcription;
- image analysis;
- video analysis;
- report drafting;
- question answering over local evidence.

The platform must continue to work with AI disabled using deterministic ingestion, matching, indexing, search, deduplication, timelines, and exports.

External model providers must use explicit user-supplied credentials and display the provider used for each operation.

## 13. Source quality controls

Synoptic should help users understand source quality without pretending to produce objective truth.

Source controls should include:

- first-party versus secondary-source labels;
- publisher identity;
- source transparency;
- geographic scope;
- language;
- update history;
- correction history where available;
- technical reliability;
- duplicate and syndication detection;
- source diversity;
- user feedback;
- source-specific access limitations;
- known paywall or authentication requirements.

The platform should avoid allowing one high-volume source to dominate simply because it publishes more frequently.

## 14. Privacy-preserving profiles

Synoptic should separate different identities and contexts.

Possible profiles:

- personal;
- professional;
- research;
- anonymous research;
- whistleblowing recipient;
- team;
- public publisher.

Each profile should have separate:

- credentials;
- source history;
- alerts;
- preferences;
- workspaces;
- exports;
- telemetry settings;
- retention policies.

A user should be able to create a private research workspace without exposing the subject of their research to a central service.

## 15. Public and private publishing

A workspace may be:

- private;
- shared with selected collaborators;
- shared with an organisation;
- published as a read-only dashboard;
- published as a recurring report;
- exposed through an API;
- exported as a static evidence package.

Public publishing must allow the owner to select exactly what is exposed:

- sources;
- items;
- summaries;
- evidence;
- names;
- locations;
- timestamps;
- annotations;
- attachments.

Private source material and whistleblower identity must never be included accidentally.

## 16. Notifications and actionability

Synoptic should not only inform users; it should help them act.

Notification channels may include:

- in-app;
- email;
- desktop notifications;
- webhooks;
- Matrix;
- Slack;
- Discord;
- task systems;
- calendar events;
- local scripts.

Notifications should support:

- immediate alerts;
- batched alerts;
- daily briefings;
- weekly briefings;
- quiet hours;
- escalation;
- acknowledgement;
- snoozing;
- deduplication;
- severity;
- evidence links;
- direct links to the relevant workspace or research question.

## 17. Security and governance

The platform requires:

- secure credential storage;
- workspace isolation;
- role-based permissions;
- audit logs;
- encryption;
- safe file handling;
- SSRF protection;
- outbound request controls;
- secret redaction;
- retention policies;
- backup controls;
- deletion workflows;
- plugin permissions;
- source-route visibility;
- incident response procedures.

High-risk modes such as whistleblowing require separate infrastructure, threat modelling, independent audits, and no claims of perfect anonymity.

## 18. Implementation order

Before the dashboard, implement:

1. universal observation and evidence model;
2. connector interface and registry;
3. source discovery engine;
4. scheduler and job system;
5. source health and access-resilience layer;
6. event and clustering engine;
7. entity and relationship model;
8. Follow, Research, Incident, Field, and Idea models;
9. claims, annotations, timelines, and contradictions;
10. rules and automation;
11. alerts and recurring briefings;
12. secure exports;
13. local document and media ingestion;
14. collaboration and permissions;
15. whistleblowing isolation;
16. plugin interface;
17. comprehensive tests and migration tooling;
18. dashboard and visual workspace.

## 19. Complete product definition

Synoptic should become:

> A user-controlled system for discovering, monitoring, researching, verifying, organising, collaborating on, and publishing information from any source or medium.

It should work for a single person, a research team, a newsroom, an NGO, a company, a public-interest organisation, or a self-hosted private installation.

It must remain:

- free-first;
- self-hostable;
- evidence-preserving;
- modality-neutral;
- source-agnostic;
- extensible;
- privacy-conscious;
- usable without paid APIs;
- useful without AI;
- transparent about uncertainty;
- resilient when networks or sources fail.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.
