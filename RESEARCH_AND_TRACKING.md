# Synoptic Research and Following Model

Synoptic must support both:

- **Following** something over time; and
- **Researching** something deliberately.

These are related but different workflows and should not be forced into one generic feed.

## 1. Follow mode

Follow mode is continuous monitoring.

A user can follow:

- a field;
- an idea;
- a person;
- an organisation;
- a product;
- a technology;
- a place;
- a market;
- a project;
- an incident;
- an event;
- a question;
- a set of sources;
- any combination of these.

A follow configuration contains:

- name;
- description;
- scope;
- tracked topics;
- tracked entities;
- locations;
- keywords and phrases;
- inclusion rules;
- exclusion rules;
- source groups;
- languages;
- update frequency;
- priority;
- alert policy;
- retention policy;
- dashboard view;
- notes.

Follow mode continuously collects new observations, detects changes, updates timelines, and alerts the user when configured conditions are met.

Examples:

- Follow the development of a technology.
- Follow a specific company and its competitors.
- Follow an incident as it develops.
- Follow a scientific field.
- Follow a local construction project.
- Follow an idea across articles, videos, papers, podcasts, and social sources.

## 2. Research mode

Research mode is an active investigation workspace.

It should help the user:

- define a research question;
- collect material from multiple modalities;
- search the collected evidence;
- save relevant items;
- annotate text, images, documents, audio, and video;
- create claims and supporting evidence;
- compare sources;
- identify contradictions;
- build a timeline;
- map entities and relationships;
- track unanswered questions;
- record hypotheses;
- separate facts from interpretations;
- create a briefing or report;
- share or export the result.

Research mode must never hide the original evidence behind an AI-generated answer.

## 3. Incident mode

Incident mode is a specialised research/following workspace for something that unfolds over time.

An incident could be:

- a security event;
- a product failure;
- a transport disruption;
- a natural event;
- a public controversy;
- a legal or regulatory development;
- a business crisis;
- a local event;
- any user-defined occurrence.

Incident mode should provide:

- start and end time;
- incident status;
- event timeline;
- first report;
- source chronology;
- corroboration;
- conflicting claims;
- affected entities and locations;
- current assessment;
- evidence attachments;
- open questions;
- change notifications;
- post-incident summary.

Incident mode must not define Synoptic's identity. It is one reusable workspace template.

## 4. Field mode

Field mode is for broad, long-running areas of interest:

- cybersecurity;
- climate;
- robotics;
- energy;
- medicine;
- education;
- economics;
- public policy;
- a technical discipline;
- any field the user defines.

Field mode should combine:

- source discovery;
- topic maps;
- entity tracking;
- new research;
- important developments;
- trend changes;
- recurring briefings;
- key sources;
- terminology;
- open questions;
- historical context.

The user controls the scope. Synoptic must not assume that every field is news-driven.

## 5. Idea mode

Idea mode follows the evolution of a concept, argument, proposal, standard, technique, or cultural idea.

It should support:

- alternative terminology;
- related concepts;
- origin and first appearance;
- people and organisations associated with it;
- supporting and opposing arguments;
- references across modalities;
- versions and changes;
- adoption signals;
- open questions;
- user-defined interpretation.

## 6. Shared evidence model

Follow mode and research mode must use the same underlying records.

A collected item can be:

- observed;
- matched;
- saved;
- annotated;
- linked to a claim;
- linked to an entity;
- placed on a timeline;
- marked as corroborating;
- marked as contradictory;
- cited in a report;
- excluded with a reason.

The user should never have to collect the same source twice just because they switched from following to researching.

## 7. Research objects

The data model should include:

- Workspace;
- Follow;
- ResearchProject;
- Incident;
- ResearchQuestion;
- Topic;
- Entity;
- Location;
- Source;
- Observation;
- Item;
- ItemVersion;
- Evidence;
- Claim;
- Annotation;
- Hypothesis;
- Relationship;
- TimelineEvent;
- Task;
- SavedSearch;
- Alert;
- Report;
- Export.

## 8. Research workflow

A typical workflow:

1. Create a workspace.
2. Choose a blank workspace or a template: Follow, Research, Incident, Field, or Idea.
3. Define the subject and scope.
4. Add keywords, entities, locations, and questions.
5. Discover and add sources.
6. Collect text, video, audio, documents, images, APIs, and other material.
7. Let Synoptic normalise, index, deduplicate, and classify observations.
8. Review the evidence stream.
9. Save relevant material.
10. Build a timeline, entity map, and claim set.
11. Track open questions.
12. Generate a cited briefing or export a research package.
13. Keep the workspace live for continued monitoring if desired.

## 9. Research versus AI

AI may help with:

- source discovery;
- query expansion;
- transcription;
- OCR;
- summarisation;
- clustering;
- entity extraction;
- comparison;
- question answering;
- report drafting.

AI must not:

- invent evidence;
- silently alter source content;
- present inference as fact;
- remove contradictory sources;
- replace the original source link;
- make the product unusable when AI is disabled.

Every generated statement should identify the evidence supporting it and whether it is:

- directly extracted;
- inferred;
- summarised;
- user-entered;
- unresolved.

## 10. Dashboard implications

The dashboard should support different layouts for different workspace types.

### Follow dashboard

- latest matching observations;
- what changed;
- alerts;
- source health;
- topic activity;
- timeline;
- saved filters.

### Research dashboard

- research questions;
- evidence inbox;
- claims and citations;
- notes;
- timeline;
- entity map;
- contradictions;
- tasks;
- report/export status.

### Incident dashboard

- incident status;
- chronology;
- live updates;
- affected entities;
- source confidence;
- corroboration;
- open questions;
- current assessment.

### Field dashboard

- developments;
- research papers;
- source map;
- terminology;
- trends;
- key entities;
- unanswered questions;
- recurring briefing.

Users should be able to switch modes or add mode-specific panels without moving their collected evidence.

## 11. Product rule

Synoptic is not only a place to consume updates.

It is a place to:

> follow a subject, investigate it, organise evidence about it, understand change over time, and produce a defensible result.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

## Sequence status

Any phases, batches, implementation orders, or rollout sequences written in this supporting document are historical or subject-specific source material. The only active implementation sequence is in [ROADMAP.md](ROADMAP.md).