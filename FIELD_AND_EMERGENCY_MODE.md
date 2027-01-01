# Synoptic Field and Emergency Mode

Synoptic should provide a dedicated operating mode for people living, working, researching, or responding in:

- war zones;
- disaster zones;
- conflict-affected areas;
- areas under occupation or blockade;
- regions with censorship or network disruption;
- refugee and displacement settings;
- wildfire, flood, earthquake, storm, or volcanic-risk areas;
- public-health emergencies;
- infrastructure failures;
- remote or low-connectivity areas.

This mode must be useful to civilians, local communities, journalists, humanitarian workers, researchers, emergency coordinators, and trusted organisations.

It must not present itself as a guaranteed safety system. Every alert and status must show its source, age, confidence, and limitations.

## 1. Field mode interface

Field Mode should provide a fast, low-bandwidth interface with:

- current alerts;
- local map;
- last known source update;
- incident timeline;
- safe-service directory;
- route and road status;
- shelter and aid locations;
- medical facilities;
- water and food points;
- power and communications status;
- live audio/video sources;
- community reports;
- offline data status;
- battery and bandwidth mode;
- emergency contacts;
- language switcher;
- one-tap report submission.

The interface must remain usable on older phones and small screens.

## 2. Low-bandwidth and offline-first operation

Field Mode should work when connectivity is slow, expensive, intermittent, or absent.

Required capabilities:

- text-first mode;
- compressed images;
- optional video loading;
- audio-only mode;
- progressive synchronisation;
- resumable downloads;
- queued submissions;
- local encrypted cache;
- offline maps;
- offline source lists;
- offline alerts;
- offline notes;
- delayed evidence upload;
- local search;
- battery-saving mode;
- data-budget controls;
- Wi-Fi-only media option;
- source priority settings.

The user must see whether information is:

- live;
- recently synced;
- stale;
- cached;
- incomplete;
- awaiting verification.

## 3. Emergency alerts

Synoptic should support standards and sources used for public warnings.

It should ingest:

- Common Alerting Protocol feeds;
- national and local emergency alerts;
- weather warnings;
- earthquake and tsunami alerts;
- wildfire alerts;
- volcanic activity;
- public-health alerts;
- power and infrastructure alerts;
- transport closures;
- humanitarian coordination notices;
- evacuation notices.

CAP is designed as a general format for all-hazard public warnings and can be delivered over multiple networks. Synoptic should use it where official feeds are available. genui{"refs":["turn154197419search8","turn154197419search11"]}

Every alert should show:

- issuing authority;
- alert type;
- severity;
- urgency;
- certainty;
- affected area;
- effective time;
- expiry time;
- action guidance;
- original alert;
- collection time;
- update history.

Synoptic must not invent evacuation or safety instructions. It may present official instructions, user-created notes, and clearly labelled analysis separately.

## 4. Local map and essential services

The map should work offline where licensing permits.

Useful layers include:

- roads and bridges;
- closures;
- hospitals and clinics;
- shelters;
- pharmacies;
- water points;
- food distribution;
- fuel;
- power facilities;
- communications points;
- schools;
- public buildings;
- checkpoints where publicly and safely documented;
- damaged infrastructure;
- flood and fire zones;
- evacuation areas;
- landmine or danger warnings where verified by an authorised source;
- humanitarian facilities;
- community resources.

Each location should show:

- source;
- last verification;
- operating status;
- opening times;
- accessibility;
- reported capacity where available;
- confidence;
- whether the information is official, humanitarian, community-reported, or inferred.

Maps should avoid exposing sensitive locations that could endanger civilians, shelters, medical staff, or aid workers. Sensitive layers should require explicit user or organisation configuration.

## 5. Community reporting

Users should be able to submit:

- incident reports;
- requests for assistance;
- road closures;
- missing services;
- damaged infrastructure;
- available supplies;
- medical needs;
- shelter capacity;
- missing-person information where appropriate;
- eyewitness observations;
- photos, audio, video, and documents.

Reports should support:

- text;
- voice;
- images;
- video;
- location;
- approximate location;
- time;
- category;
- urgency;
- language;
- anonymous or identified submission;
- follow-up;
- delayed upload;
- low-bandwidth submission.

Community reports must be labelled as reports, not facts, until verified.

## 6. Verification and corroboration

Field conditions create fast-moving rumours and incomplete data.

Synoptic should show:

- number of independent reports;
- source types;
- time consistency;
- location consistency;
- first report;
- official confirmation;
- humanitarian confirmation;
- conflicting reports;
- stale reports;
- user corrections;
- verification status.

Possible statuses:

- unverified;
- reported by one source;
- corroborated;
- officially confirmed;
- disputed;
- outdated;
- resolved;
- false or retracted according to documented evidence.

The system must preserve the underlying reports and explain status changes.

## 7. Humanitarian information

Synoptic should support public humanitarian sources such as:

- ReliefWeb;
- GDACS;
- OCHA feeds and reports;
- humanitarian situation reports;
- public response maps;
- public NGO updates;
- shelter and service directories;
- public logistics notices;
- public health information;
- public displacement information;
- open mapping projects.

ReliefWeb provides programmatic access to humanitarian reports and disaster-related data through an API, subject to its reuse terms. GDACS provides disaster notifications, coordination information, and mapping-related services. genui{"refs":["turn154197419search0","turn154197419search2"]}

Synoptic should preserve source attribution and respect each provider's terms.

## 8. Open mapping and local map improvement

Synoptic should support open mapping workflows:

- import open geospatial data;
- use offline map packages;
- compare map versions;
- accept local corrections;
- record who changed a map layer;
- export mapping tasks;
- link map changes to evidence;
- integrate with humanitarian mapping projects where permitted.

Humanitarian OpenStreetMap work demonstrates the value of rapidly improving roads, buildings, and essential-service mapping in areas where data is incomplete or outdated. genui{"citation":{"ref":"turn154197419search4"}}

## 9. Communications resilience

Field Mode should support multiple communication routes:

- normal internet;
- alternate proxy or relay;
- remote collectors;
- Tor where appropriate;
- SMS gateway;
- email;
- radio or radio-feed metadata;
- mesh or local network integrations;
- delayed synchronisation;
- USB or local file transfer;
- QR-based transfer of small signed data packages.

Any offline or mesh feature should make clear whether data is current, delayed, or locally generated.

## 10. Secure reporting and whistleblowing

Field Mode should connect to the secure whistleblowing system when an organisation enables it.

Use cases include:

- reporting abuses;
- documenting attacks;
- reporting corruption;
- submitting evidence to journalists or NGOs;
- reporting missing services;
- providing confidential humanitarian information.

Secure reports must be isolated from public maps and ordinary dashboards until a trusted recipient deliberately publishes or shares them.

## 11. Live media and local information

Field Mode should allow users to follow:

- official broadcasters;
- local radio;
- emergency radio;
- public service announcements;
- livestreams;
- local community channels;
- humanitarian briefings;
- audio-only feeds;
- caption and transcript sources.

Live media should be presented with source, location, language, programme, status, and last-check information.

When embedding is not permitted, Synoptic should provide an official link.

## 12. Language and accessibility

Field Mode should prioritise:

- local-language interfaces;
- translation;
- original-language display;
- voice input;
- text-to-speech;
- captions;
- large text;
- high contrast;
- simple navigation;
- icon and text combinations;
- screen-reader support;
- right-to-left languages;
- transliteration where useful.

Translations must be marked as translations and must not replace the original alert.

## 13. Personal safety and location handling

Field Mode must give users control over location precision.

Location options:

- exact;
- approximate;
- neighbourhood;
- city;
- region;
- hidden;
- no location.

The system should never automatically publish a user's current location.

A user may create a private check-in or status record, but it should remain private unless explicitly shared.

## 14. Operational coordination

Trusted organisations may use private Field workspaces for:

- needs assessments;
- task assignments;
- supply coordination;
- shelter capacity;
- medical resource tracking;
- volunteer coordination;
- incident updates;
- source review;
- map corrections;
- situation reports.

Coordination workspaces should support roles, assignments, approvals, audit history, and export.

## 15. Field reports and briefings

Synoptic should generate:

- local situation reports;
- incident briefings;
- map-based reports;
- needs summaries;
- service availability reports;
- source and evidence packages;
- change reports;
- morning and evening briefings;
- offline printable reports.

Reports must include:

- collection time;
- data age;
- source list;
- uncertainty;
- gaps;
- affected area;
- open questions;
- actions only when explicitly sourced or user-entered.

## 16. Safety boundaries

Synoptic must not claim:

- that an area is safe;
- that a route is safe;
- that an alert is complete;
- that a community report is verified without evidence;
- that a source is trustworthy solely because it is popular;
- that an absent alert means an absent danger.

The correct language is:

- “No current alert was found from configured sources.”
- “This information was last updated at…”
- “This report is unverified.”
- “Sources disagree.”
- “Coverage is incomplete.”
- “Follow official local instructions where available.”

## 17. Acceptance criteria

Field Mode is useful when a user can:

1. open a low-bandwidth local overview;
2. receive official alerts;
3. see the source and age of every alert;
4. access cached maps and service information offline;
5. submit reports with delayed synchronisation;
6. view community reports separately from verified information;
7. follow local audio, video, radio, and public feeds;
8. use local languages and accessible controls;
9. configure exact or approximate location sharing;
10. use alternate access routes when networks are restricted;
11. create a secure report when necessary;
12. export a current situation package;
13. understand uncertainty and data gaps;
14. continue working when external sources are temporarily unavailable.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.
