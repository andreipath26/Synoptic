# Synoptic OSINT Capability Specification

Synoptic should provide a broad, lawful, evidence-preserving OSINT capability.

OSINT means intelligence produced from publicly available, legally accessible information. Synoptic must not treat OSINT as permission to access private accounts, bypass authentication, exploit systems, dox people, or conduct unauthorised surveillance.

## 1. OSINT collection

Synoptic should collect and organise publicly accessible information from:

- websites;
- RSS and Atom;
- sitemaps;
- search results where permitted;
- public APIs;
- public documents;
- public reports;
- public datasets;
- newsrooms;
- government portals;
- scientific repositories;
- public repositories;
- software release pages;
- public social and federated sources;
- podcasts;
- video channels;
- livestream metadata;
- public images;
- maps and geospatial datasets;
- public company records;
- public regulatory records;
- public court and legislative information where legally available;
- public infrastructure records;
- user-provided files and URLs.

Every collection job must retain source URL, collection time, access route, source type, content hash, and processing history.

## 2. Source discovery

Given a subject, entity, location, domain, organisation, incident, or question, Synoptic should discover:

- official sources;
- primary documents;
- specialist publications;
- local sources;
- regional sources;
- technical sources;
- academic sources;
- public datasets;
- relevant social accounts;
- public video and podcast channels;
- related organisations;
- source citations;
- alternate terminology;
- translations and aliases.

Discovered sources must be ranked by relevance, authority, freshness, independence, geographic coverage, accessibility, and duplication.

The user must see why each source was discovered and be able to approve or reject it.

## 3. Entity and identity research

Synoptic should support public-source research on:

- organisations;
- companies;
- products;
- software projects;
- public officials;
- public figures;
- researchers;
- authors;
- publishers;
- domains;
- accounts;
- locations;
- events;
- aliases and names.

Entity resolution should support:

- aliases;
- spelling variants;
- translations;
- usernames;
- organisation names;
- domain relationships;
- public biographies;
- public affiliations;
- employment and publication history;
- source-backed relationships;
- confidence and ambiguity.

The platform must avoid automatically merging people or entities solely because names look similar.

It must not be used to expose private individuals, publish personal addresses, or create harassment dossiers.

## 4. Company and organisation intelligence

For public organisations and companies, Synoptic can track:

- official websites;
- leadership pages;
- public filings;
- press releases;
- public contracts;
- public procurement;
- regulatory actions;
- public financial information;
- product announcements;
- hiring pages;
- research publications;
- public repositories;
- suppliers and partners;
- subsidiaries;
- acquisitions;
- ownership records where public;
- public controversies;
- public litigation;
- geographic operations.

Every relationship should be sourced and time-bounded.

## 5. Domain and internet infrastructure OSINT

A defensive, passive infrastructure module may collect:

- RDAP and WHOIS records where available;
- DNS records;
- nameservers;
- mail records;
- certificate transparency records;
- public certificate metadata;
- ASN and BGP information;
- IP ownership;
- public hosting relationships;
- subdomain data from permitted passive sources;
- public software banners and metadata;
- public vulnerability advisories;
- public incident disclosures;
- public security.txt files;
- public repository references.

This module must be passive by default.

It must not perform:

- unauthorised port scanning;
- exploitation;
- credential attacks;
- vulnerability exploitation;
- stealth probing;
- bypassing access controls.

Active security testing belongs in a separately authorised security tool, not in Synoptic's general OSINT mode.

## 6. Social and community OSINT

Where access is permitted, Synoptic can monitor:

- public posts;
- public profiles;
- public channels;
- public forums;
- public communities;
- public comments;
- public hashtags;
- public discussions;
- public links;
- repost and citation relationships.

The system should preserve:

- post URL;
- author identity as displayed publicly;
- publication time;
- edit/deletion status where available;
- engagement metadata;
- media attachments;
- conversation context;
- source platform;
- collection time.

Privacy boundaries must be clear. Synoptic should not encourage mass profiling of private individuals.

## 7. Image and video intelligence

Synoptic should support:

- metadata extraction;
- OCR;
- captions;
- transcript generation;
- keyframes;
- scene changes;
- timestamped claims;
- visible text;
- logos and objects;
- public location clues;
- image similarity;
- perceptual hashes;
- reverse-image-search providers where the user supplies access;
- source-history comparison;
- edit and reupload tracking;
- frame-by-frame annotations.

Derived findings must link to the exact image region, video frame, or timestamp.

The system must distinguish:

- observed visual content;
- OCR;
- model interpretation;
- user annotation;
- verified external evidence.

## 8. Geospatial OSINT

Synoptic should support public geospatial research through:

- maps;
- open street data;
- satellite or aerial imagery where licensed;
- public transport data;
- weather;
- natural-disaster feeds;
- public infrastructure;
- addresses and places;
- administrative boundaries;
- land-use data;
- event locations;
- historical imagery where available;
- user-provided coordinates;
- geotagged public material.

Capabilities should include:

- map layers;
- coordinate lookup;
- geocoding through optional providers;
- reverse geocoding;
- proximity search;
- geofences;
- location timelines;
- route and distance analysis;
- source-linked map markers;
- uncertainty radius;
- historical comparison.

The system must not invent precise locations from weak evidence.

## 9. Document and public-record research

Synoptic should support:

- government reports;
- court documents;
- regulatory filings;
- procurement records;
- policy documents;
- research papers;
- corporate reports;
- public meeting minutes;
- budgets;
- legislation;
- technical standards;
- public datasets;
- archived webpages.

Processing should preserve:

- document version;
- publication date;
- page number;
- section;
- table;
- figure;
- source URL;
- download time;
- document hash;
- extracted text;
- OCR status;
- translation status.

## 10. Repository and technical OSINT

Synoptic should track public code and technical ecosystems:

- repositories;
- commits;
- branches and releases;
- issues;
- pull requests;
- security advisories;
- package releases;
- dependency changes;
- maintainers;
- documentation;
- standards;
- technical papers;
- changelogs;
- CVEs and advisories;
- public build artifacts.

Users should be able to follow a technology, project, organisation, package, vulnerability class, or ecosystem.

## 11. Timeline reconstruction

Synoptic should reconstruct events from multiple sources.

A timeline should include:

- first known observation;
- publication and collection times;
- event time where different;
- source sequence;
- updates;
- corrections;
- deleted or unavailable items;
- corroboration;
- contradictions;
- confidence;
- gaps;
- related entities;
- user annotations.

The timeline must distinguish what happened from when someone reported it.

## 12. Claim and narrative analysis

Synoptic should let users track claims.

A claim may be:

- supported;
- partially supported;
- contradicted;
- unresolved;
- superseded;
- withdrawn;
- user-entered;
- source-stated;
- model-generated.

Each claim should link to:

- supporting evidence;
- contradicting evidence;
- source statements;
- publication times;
- related claims;
- reviewer notes;
- confidence;
- status history.

The system must not automatically declare a claim true or false without showing the evidence.

## 13. Source triangulation

For important findings, Synoptic should compare:

- independent sources;
- first-party statements;
- eyewitness or local reporting where public;
- official documents;
- specialist analysis;
- media reports;
- historical records;
- visual evidence;
- timestamps;
- geographic consistency;
- technical consistency.

It should identify when multiple sources are simply copying the same origin. Ten syndicated copies do not equal ten independent confirmations.

## 14. Disinformation and manipulation analysis

Synoptic may help users analyse public information quality through:

- duplicate detection;
- source-chain tracking;
- publication timing;
- edited-page history;
- account and content history;
- coordinated phrasing;
- repeated claims;
- missing context;
- image and video reuse;
- conflicting dates;
- suspicious attribution;
- correction history;
- provenance gaps.

This should be presented as evidence and indicators, not as an automatic political truth machine.

## 15. Dark-web and restricted-source boundary

Synoptic should not include unauthorised access to private systems, stolen accounts, credential markets, or illicit data.

If a future module handles publicly reachable onion services or legally obtained restricted material, it must be:

- explicitly enabled;
- isolated;
- legally reviewed;
- source-attributed;
- access-logged;
- subject to strict retention;
- protected against malware;
- separated from ordinary public-source workflows.

The default product should focus on lawful public sources and user-provided material.

## 16. OSINT case management

An OSINT investigation workspace should include:

- case name;
- objective;
- scope;
- legal and ethical constraints;
- entities;
- locations;
- research questions;
- source list;
- collection history;
- evidence;
- claims;
- timeline;
- tasks;
- analysts;
- review states;
- confidence;
- report;
- publication decision;
- retention deadline.

Users should be able to freeze evidence, record changes, and export a complete case bundle.

## 17. OSINT reporting

Reports should support:

- executive summary;
- scope and methodology;
- key findings;
- source table;
- evidence links;
- timeline;
- entity relationships;
- geospatial views;
- confidence and uncertainty;
- limitations;
- competing explanations;
- appendices;
- redaction;
- citation export;
- revision history.

Reports must label:

- directly observed information;
- source claims;
- analyst assessments;
- model-generated text;
- unresolved issues.

## 18. OSINT automation

Users may automate:

- source discovery;
- source health checks;
- entity updates;
- domain certificate changes;
- new releases;
- new public filings;
- new videos;
- new papers;
- new public incidents;
- timeline updates;
- contradictions;
- source disappearance;
- report generation;
- scheduled briefings.

Automation must show the trigger, input, processing, output, and action taken.

## 19. OSINT safety controls

The platform must include:

- consent and privacy warnings;
- source-use restrictions;
- public/private workspace boundaries;
- anti-doxxing controls;
- restricted personal-data handling;
- rate limits;
- audit logs;
- safe file processing;
- malware isolation;
- retention controls;
- role permissions;
- abuse reporting;
- export redaction;
- publication review;
- clear legal and ethical boundaries.

## 20. OSINT completion criteria

Synoptic has a rounded OSINT capability when users can:

- define an investigation or monitoring objective;
- automatically discover relevant public sources;
- collect text, video, audio, images, documents, APIs, repositories, and geospatial data;
- resolve entities without careless identity merging;
- reconstruct timelines;
- map relationships;
- compare perspectives;
- triangulate evidence;
- track claims;
- identify contradictions and provenance gaps;
- monitor passive infrastructure data;
- collaborate securely;
- generate a cited report;
- preserve an auditable evidence package;
- work without paid providers;
- run locally or on a self-hosted server;
- operate within clear legal, privacy, and safety boundaries.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.
