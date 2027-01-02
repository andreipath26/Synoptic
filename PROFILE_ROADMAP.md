# Synoptic Operational Profile Roadmap

Synoptic will support a large library of configurable operational profiles.

Profiles are templates, not separate products. Each profile can define:

- dashboard layout;
- source packs;
- terminology;
- alert types;
- map layers;
- workflows;
- permissions;
- report formats;
- retention policies;
- integrations;
- default filters;
- accessibility settings.

Users can select one profile, combine several profiles, or create a custom profile.

## Profile composition

A profile is made from reusable components:

- source pack;
- dashboard layout;
- workspace template;
- alert pack;
- map-layer pack;
- research workflow;
- report template;
- role and permission template;
- terminology pack;
- language pack;
- integration pack.

Example combinations:

- Humanitarian Convoy + Journalist + Conflict Researcher;
- Critical Infrastructure + Cybersecurity Intelligence + Emergency Management;
- Traveller + Family Safety + Local Community;
- Newsroom Editor + Fact Checker + Investigative Journalist;
- Disaster Response + Search and Rescue + Medical Response.

## Profile library

### Personal and community

- Personal Awareness — topics, local events, and global developments.
- Family Safety — emergency contacts, shelters, alerts, routes, and check-ins.
- Traveller — travel advisories, transport, border status, and hazards.
- Expatriate — home-country and host-country monitoring.
- Community Coordinator — local reports, needs, resources, and volunteers.
- Accessibility User — voice, captions, simplified layouts, and accessible alerts.
- Offline User — cached maps, delayed synchronisation, and low-bandwidth operation.

### Journalism and research

- Journalist — travel safety, sources, incidents, and evidence.
- Investigative Journalist — research projects, claims, documents, and timelines.
- Newsroom Editor — assignment management, verification, and publishing.
- OSINT Analyst — multi-source collection, entities, events, and provenance.
- Fact Checker — claims, contradictions, corrections, and source comparison.
- Academic Researcher — papers, datasets, citations, and research notes.
- Historical Researcher — archives, timelines, versions, and historical sources.
- Documentary Researcher — video, audio, images, interviews, and media evidence.
- Election Observer — public events, election information, incidents, and verification.
- Human Rights Monitor — public documentation, incidents, testimony, and evidence chains.
- Whistleblowing Recipient — secure submissions, source communication, and case review.

### Humanitarian and emergency response

- Humanitarian Organisation — aid delivery, needs, shelters, and affected populations.
- Humanitarian Convoy — movement safety, roads, hazards, check-ins, and services.
- Disaster Response Team — damage, warnings, maps, resources, and coordination.
- Search and Rescue — incident locations, access routes, weather, and team coordination.
- Emergency Management — common operating picture, alerts, resources, and agencies.
- Civil Protection — public warnings, evacuation, infrastructure, and local response.
- Medical Response — hospitals, clinics, supplies, access, and health incidents.
- Public Health Team — outbreaks, health advisories, capacity, and public information.
- Fire and Rescue — fire, smoke, weather, access routes, and affected infrastructure.
- Shelter Coordinator — capacity, supplies, arrivals, and service status.
- Volunteer Coordinator — volunteers, tasks, supplies, and local needs.
- Missing Persons Coordinator — public reports, case records, locations, and follow-up.

### Public safety and government

- Police Public Safety — public incidents, emergencies, road safety, and coordination.
- Emergency Communications — alerts, public messages, and information verification.
- Local Government — public services, infrastructure, events, and community reports.
- Border and Transport Authority — crossings, roads, ports, airports, and disruptions.
- Diplomatic Mission — regional risk, citizen support, travel status, and alerts.
- Consular Assistance — citizens abroad, crisis updates, and assistance coordination.
- Public Event Safety — crowds, transport, weather, incidents, and emergency services.
- Campus Safety — university incidents, alerts, facilities, and student support.
- Prison and Detention Oversight — public incidents, inspections, health, and accountability.

### Security and risk

- Defence Situational Awareness — strategic public-source conflict and regional monitoring.
- Conflict Researcher — actors, incidents, timelines, humanitarian impact, and sources.
- Corporate Security — travel, facilities, incidents, and regional risk.
- Executive Protection Support — public events, travel advisories, and infrastructure.
- Risk Intelligence Team — country, regional, political, and operational risk.
- Business Continuity — disruptions, suppliers, facilities, and recovery.
- Supply Chain Risk — ports, roads, borders, suppliers, weather, and incidents.
- Insurance and Catastrophe Analysis — public damage, disasters, claims context, and timelines.
- Critical Infrastructure Operator — power, water, telecoms, transport, and public disruptions.
- Cybersecurity Intelligence — public advisories, vulnerabilities, repositories, and threat reporting.

### Specialist information

- Energy and Utilities — supply, outages, markets, and infrastructure.
- Maritime Operations — ports, shipping, weather, incidents, and navigation notices.
- Aviation Operations — airports, airspace notices, weather, and disruptions.
- Climate and Environment — weather, climate, fires, floods, pollution, and ecosystems.
- Agriculture and Food Security — weather, crops, logistics, disease, and markets.
- Technology and AI — research, releases, companies, papers, and ecosystem changes.
- Open-Source Software — repositories, releases, issues, dependencies, and vulnerabilities.
- Financial and Market Research — companies, markets, filings, macro events, and analysis.
- Real Estate and Urban Planning — planning, construction, transport, zoning, and development.
- Education and Policy — research, legislation, institutions, and public debate.
- Arts, Culture, and Media — events, creators, releases, criticism, and trends.

## Roadmap phases

### Phase 1 — Profile framework

- define the profile schema;
- define profile composition;
- create profile metadata;
- create source-pack references;
- create dashboard-layout references;
- create alert-pack references;
- create map-layer references;
- create workflow references;
- create report-template references;
- support custom profiles;
- support profile combinations;
- support import and export.

### Phase 2 — Core profiles

Implement the first complete profiles:

- Personal Awareness;
- Traveller;
- Journalist;
- OSINT Analyst;
- Researcher;
- Humanitarian Organisation;
- Emergency Management;
- Conflict Researcher;
- Critical Infrastructure;
- Cybersecurity Intelligence.

Each profile must be functional end to end, not just a label.

### Phase 3 — Field and emergency profiles

- Humanitarian Convoy;
- Disaster Response Team;
- Search and Rescue;
- Civil Protection;
- Medical Response;
- Public Health Team;
- Fire and Rescue;
- Shelter Coordinator;
- Volunteer Coordinator;
- Missing Persons Coordinator;
- Community Coordinator;
- Offline User.

### Phase 4 — Journalism and public-interest profiles

- Investigative Journalist;
- Newsroom Editor;
- Fact Checker;
- Documentary Researcher;
- Historical Researcher;
- Election Observer;
- Human Rights Monitor;
- Whistleblowing Recipient;
- Emergency Communications.

### Phase 5 — Government and public-safety profiles

- Police Public Safety;
- Local Government;
- Border and Transport Authority;
- Diplomatic Mission;
- Consular Assistance;
- Public Event Safety;
- Campus Safety;
- Prison and Detention Oversight.

These profiles should focus on public information, emergency coordination, accountability, and evidence management.

### Phase 6 — Business and infrastructure profiles

- Corporate Security;
- Executive Protection Support;
- Risk Intelligence Team;
- Business Continuity;
- Supply Chain Risk;
- Insurance and Catastrophe Analysis;
- Critical Infrastructure Operator;
- Energy and Utilities;
- Maritime Operations;
- Aviation Operations.

### Phase 7 — Specialist profiles

- Climate and Environment;
- Agriculture and Food Security;
- Technology and AI;
- Open-Source Software;
- Financial and Market Research;
- Real Estate and Urban Planning;
- Education and Policy;
- Arts, Culture, and Media.

### Phase 8 — Profile marketplace and community packs

- publish profile packs;
- publish source packs;
- publish dashboard layouts;
- publish alert packs;
- publish map-layer packs;
- publish report templates;
- version packs;
- sign packs;
- inspect permissions;
- display paid-provider requirements;
- allow ratings and reviews;
- support organisation-private packs;
- support community-maintained packs.

## Profile acceptance criteria

A profile is complete only when it has:

- a defined user and use case;
- relevant source defaults;
- relevant dashboard layout;
- relevant alerts;
- relevant map layers;
- relevant terminology;
- relevant workflows;
- relevant report templates;
- permissions and privacy settings;
- accessibility settings;
- documentation;
- test data;
- acceptance tests;
- import/export support;
- a clear list of limitations.

A profile must not be considered complete merely because it appears in a selector.

## User control

Users can:

- change profiles;
- combine profiles;
- create custom profiles;
- edit source packs;
- remove default sources;
- change alert rules;
- change dashboards;
- change map layers;
- change terminology;
- change language;
- disable automation;
- export the profile;
- share the profile;
- reset to defaults.

Profiles are starting points, not restrictions on what users may research.

## Profile roadmap completion

The profile roadmap is complete when Synoptic can support:

- general personal awareness;
- travel and family safety;
- journalism and research;
- OSINT and fact checking;
- humanitarian and disaster response;
- emergency management;
- public-safety coordination;
- infrastructure and business risk;
- specialist fields;
- secure whistleblowing;
- custom user-defined operating profiles;
- profile combinations;
- community and organisation profile packs.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

## Sequence status

Any phases, batches, implementation orders, or rollout sequences written in this supporting document are historical or subject-specific source material. The only active implementation sequence is in [ROADMAP.md](ROADMAP.md).