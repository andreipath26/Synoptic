# Synoptic Dashboard Modes

Synoptic will provide three dashboard tabs that operate on the same workspace data.

The tabs are different ways to understand the same information. They are not separate products, databases, or collection systems.

## Tab 1: Command Center

Purpose: maximum situational awareness and fast monitoring.

Best for:

- live monitoring;
- active incidents;
- operations;
- alerts;
- rapidly changing subjects;
- high-volume source collections.

Primary panels:

- evidence stream;
- event and alert queue;
- tracked-topic metrics;
- active alerts;
- live sources;
- source health;
- priority filters;
- key-development timeline;
- processing status;
- ingestion failures.

Characteristics:

- dense layout;
- compact cards;
- priority and severity markers;
- fast filters;
- real-time updates;
- visible system health;
- minimal writing space;
- direct links to evidence.

## Tab 2: Research Desk

Purpose: deep investigation, analysis, comparison, and writing.

Best for:

- research projects;
- OSINT investigations;
- academic work;
- incident analysis;
- claim verification;
- building reports;
- collaborative review.

Primary panels:

- project tree;
- research questions;
- claims;
- evidence;
- citations;
- source inspector;
- timeline;
- notes;
- contradictions;
- tasks;
- draft report;
- entity relationships.

Characteristics:

- spacious reading layout;
- evidence-first cards;
- annotation tools;
- source provenance;
- claim status;
- side-by-side comparison;
- reviewer comments;
- report drafting.

## Tab 3: Modular World View

Purpose: a flexible overview that users can configure into any workspace.

Best for:

- first-run World Now;
- broad fields;
- personal monitoring;
- mixed-media workspaces;
- executive overview;
- local-area views;
- technology or market monitoring.

Available widgets:

- world or local map;
- latest activity;
- live video/audio source;
- topic activity;
- source grid;
- entity activity;
- timeline;
- trend chart;
- alert list;
- watchlist;
- source health;
- saved searches;
- briefing;
- research questions;
- event clusters;
- media gallery;
- document activity.

Characteristics:

- draggable widgets;
- resizable panels;
- saved layouts;
- user-defined columns;
- optional map;
- multiple live sources;
- broad overview;
- widgets can be added, removed, duplicated, or hidden.

## Shared workspace state

All tabs share:

- workspace;
- sources;
- source groups;
- observations;
- evidence;
- entities;
- topics;
- events;
- incidents;
- claims;
- annotations;
- timelines;
- alerts;
- saved searches;
- filters;
- permissions;
- notes;
- tasks;
- reports.

Changing a filter in one tab may optionally carry across the other tabs. Users can choose whether filters are:

- workspace-wide;
- tab-specific;
- view-specific;
- temporary.

## Tab bar

The primary workspace navigation should show:

- Command Center;
- Research Desk;
- World View.

Additional workspace navigation may include:

- Sources;
- Entities;
- Timeline;
- Evidence;
- Reports;
- Alerts;
- Settings.

The active tab must always be visible. The interface should remember the last selected tab for each workspace.

## URL and sharing behavior

Each view should have a stable URL:

- /workspace/:id/command
- /workspace/:id/research
- /workspace/:id/world

Users should be able to share a specific view when permissions allow it.

Public dashboards may expose only the World View or a deliberately published Command Center. Research Desk should be private by default because it may contain working notes, hypotheses, and sensitive evidence.

## Responsive behavior

On desktop:

- tabs are visible in the workspace header;
- panels use multi-column layouts;
- widgets can be resized and rearranged.

On tablet:

- secondary panels collapse into drawers;
- the central content remains primary;
- Command Center can switch between two-column and single-column modes.

On phone:

- tabs remain accessible;
- panels become stacked cards;
- the user can prioritise a compact feed, alerts, timeline, or live source;
- Research Desk uses bottom sheets for evidence and source inspection;
- Modular World View uses a vertical widget stream.

## Customisation

Users can:

- change the default tab;
- save a layout per workspace;
- save multiple named layouts;
- duplicate a layout;
- share a layout;
- import a layout;
- reset a layout;
- pin widgets;
- hide widgets;
- resize widgets;
- change density;
- choose light or dark theme;
- set compact or comfortable reading mode.

## Design rule

The three tabs must feel like three working modes of one serious platform:

- Command Center shows what requires attention now.
- Research Desk helps understand and verify.
- Modular World View lets the user shape the overview.

No information should be trapped in one tab. Every item must be reachable through search, evidence, and the relevant workspace views.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.
