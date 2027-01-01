# Conflict Situational Awareness Mode

Synoptic may provide public-source situational awareness for users operating in unstable, conflict-affected, disaster-affected, or restricted environments.

The purpose is to help a user understand their surroundings and make informed personal, journalistic, humanitarian, logistical, or organisational decisions.

It is not a targeting, strike-planning, or combat-command system.

## Intended users

- journalists;
- humanitarian workers;
- civilian travellers;
- researchers;
- emergency responders;
- aid organisations;
- local communities;
- security and risk teams;
- authorised personnel seeking non-operational situational awareness.

## User question

A user should be able to ask:

- What is happening around me?
- Which incidents were recently reported?
- Which roads, crossings, airports, or services are disrupted?
- What hazards have been reported?
- Which actors are publicly associated with the area?
- How old and reliable is each report?
- What official advisories apply?
- Where are hospitals, shelters, aid points, and communications?
- What information is missing or contradictory?
- What has changed since my last update?

## Area and route awareness

The user can define:

- current area;
- destination;
- route;
- radius;
- country or region;
- points of interest;
- operating area;
- places to monitor;
- time window.

Synoptic can then show:

- recent public incidents;
- official warnings;
- road and border status;
- service availability;
- weather and natural hazards;
- communications status;
- public infrastructure changes;
- humanitarian developments;
- source coverage;
- uncertainty and staleness.

Any route presentation must be based on public closures, official advisories, mapped hazards, and user-defined constraints. It must not optimise combat movement, evasion, attack, or engagement.

## Conflict overview

The platform may show:

- broad areas where conflict incidents have been reported;
- delayed event locations;
- historical changes;
- public descriptions of actors and factions;
- publicly reported areas of influence at coarse resolution;
- event types;
- civilian impact;
- infrastructure damage;
- displacement;
- humanitarian access;
- source disagreement.

The default should avoid publishing precise, current locations of vulnerable people, units, facilities, or sensitive infrastructure.

## Risk layers

Possible layers include:

- armed-conflict incidents;
- explosions or reported attacks;
- civil unrest;
- crime;
- abduction or kidnapping warnings;
- unexploded ordnance and mine warnings;
- wildfire;
- flood;
- earthquake;
- storm;
- disease outbreaks;
- infrastructure failures;
- power and water disruptions;
- communications outages;
- road and bridge closures;
- border and checkpoint status where publicly verified;
- official travel advisories;
- medical access;
- shelter availability.

Every layer must display:

- source;
- collection time;
- event time;
- confidence;
- geographic precision;
- last verification;
- status;
- known limitations.

## Decision-support brief

For a selected area or journey, Synoptic should create a brief containing:

- current situation;
- recent changes;
- major reported risks;
- affected services;
- official advisories;
- source diversity;
- conflicting information;
- data gaps;
- map;
- timeline;
- emergency contacts;
- hospitals and shelters;
- communications options;
- last update time.

It must not state that an area or route is safe. It should state what is known, what is uncertain, and what has not been verified.

## Private and secure workspaces

Organisations may require private situational-awareness workspaces with:

- role-based access;
- MFA;
- hardware security keys;
- encryption;
- tenant isolation;
- audit logs;
- secure exports;
- revocable access;
- device/session management;
- controlled source lists;
- remote wipe of local caches;
- offline encrypted packages.

These controls protect the workspace and its users. They do not add tactical combat functionality.

## Alerts

Users may receive alerts for:

- new incidents near a chosen area;
- official warnings;
- route or border changes;
- service closures;
- weather or natural hazards;
- communications changes;
- humanitarian updates;
- source contradictions;
- data becoming stale.

Alerts must include:

- what changed;
- where;
- when;
- source;
- confidence;
- expected impact;
- link to evidence.

## Offline and restricted-connectivity operation

The mode should support:

- offline maps;
- cached advisories;
- delayed synchronisation;
- low-bandwidth text mode;
- compressed media;
- SMS or email gateways where configured;
- remote collectors;
- alternate network routes;
- queued reports;
- local encrypted storage.

## Explicit exclusions

This mode must not provide:

- target selection;
- strike planning;
- weapon employment;
- combat route optimisation;
- real-time tactical unit tracking;
- engagement recommendations;
- attack timing;
- battlefield command and control;
- assistance evading detection during combat;
- unauthorised access to restricted systems.

## Product definition

Conflict Situational Awareness Mode helps users understand a changing environment and make informed decisions from public, user-provided, and authorised sources while preserving provenance, uncertainty, and data age.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.
