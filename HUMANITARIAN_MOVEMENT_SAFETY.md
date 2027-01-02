# Humanitarian Movement Safety

Synoptic should support humanitarian teams, aid organisations, journalists, medical workers, and civilian convoy operators travelling through unstable, disaster-affected, or conflict-affected areas.

The purpose is to help people understand changing conditions and make safer movement decisions from public, authorised, and user-provided information.

It is not a guarantee of safety and it is not a tactical combat system.

## 1. Movement profile

A user should be able to create a movement plan containing:

- origin;
- destination;
- planned route;
- alternate destinations;
- vehicle type;
- convoy size;
- departure time;
- expected arrival time;
- cargo category;
- medical or humanitarian mission;
- operating constraints;
- communication capabilities;
- fuel range;
- medical capability;
- accessibility requirements;
- permitted roads or crossings;
- areas to avoid;
- emergency contacts;
- team members;
- check-in schedule.

Sensitive details should remain private to the authorised workspace.

## 2. Route awareness

For a planned route, Synoptic should display:

- roadblocks;
- checkpoints where publicly documented;
- border and crossing status;
- road closures;
- damaged roads and bridges;
- flooded or blocked routes;
- reported conflict incidents;
- recent explosions or attacks;
- public reports of armed presence;
- militia or faction activity reported near the area;
- official advisories;
- humanitarian access restrictions;
- weather and natural hazards;
- hospitals and clinics;
- shelters and aid facilities;
- fuel, water, and communications;
- alternate routes;
- source age;
- source confidence;
- contradictory reports;
- information gaps.

The system must distinguish between:

- official information;
- humanitarian organisation reporting;
- verified public reporting;
- community reports;
- user reports;
- historical information;
- model-generated inference.

## 3. Movement-risk brief

Before departure, Synoptic should produce a movement-risk brief.

It should contain:

- route overview;
- latest known conditions;
- reported hazards;
- recent incidents near the route;
- known closures and access restrictions;
- service availability;
- communication coverage;
- weather;
- alternate routes;
- source list;
- confidence and uncertainty;
- data freshness;
- unresolved questions;
- emergency contacts;
- recommended verification steps.

The brief must use clear language such as:

- “Three recent public reports are associated with this route.”
- “This road closure was last confirmed two hours ago.”
- “Reports regarding the northern crossing conflict.”
- “No current information was found for this segment.”
- “Communications coverage is unknown beyond this point.”

It must never say that a route is guaranteed safe.

## 4. Public armed-presence information

Synoptic may display public, time-stamped, coarse-grained reports of:

- armed checkpoints;
- reported patrol activity;
- public faction presence;
- armed clashes;
- reported territorial changes;
- threats against aid workers;
- public security advisories;
- humanitarian access restrictions.

These reports must show:

- source;
- publication time;
- event time;
- geographic precision;
- collection time;
- confidence;
- corroboration;
- whether the information is historical or current;
- whether the source is independent or syndicated.

The platform must not provide live tactical tracking, targeting, engagement advice, or combat-route optimisation.

## 5. Risk layers

A route view should support separate layers for:

- armed conflict;
- civil unrest;
- crime;
- roadblocks and checkpoints;
- unexploded ordnance and mine warnings;
- abduction or kidnapping warnings;
- natural hazards;
- weather;
- fire;
- flood;
- disease;
- infrastructure failure;
- power;
- water;
- communications;
- medical access;
- humanitarian access;
- border and customs status;
- fuel and supply availability.

Users should be able to enable and disable layers.

Every layer should have a legend, source list, last update, and confidence indicator.

## 6. Route alternatives

Synoptic may generate route alternatives based on:

- public road closures;
- official advisories;
- mapped hazards;
- vehicle constraints;
- bridge and road condition;
- fuel range;
- medical access;
- border status;
- weather;
- communications;
- humanitarian access.

Alternatives must be labelled as information-based options, not safe-route guarantees.

The user must be able to see why a route was recommended or excluded.

The system must never optimise routes for attack, evasion, pursuit, interception, or combat operations.

## 7. Check-ins and convoy status

A movement workspace should support scheduled check-ins.

A team can configure:

- departure confirmation;
- checkpoint confirmation;
- arrival confirmation;
- timed check-ins;
- missed-check-in escalation;
- emergency contact notification;
- status messages;
- location precision;
- offline queueing;
- delayed synchronisation.

Check-ins should support:

- exact location;
- approximate location;
- named place;
- route segment;
- no location;
- text;
- voice;
- photo;
- incident note.

The user controls how much location information is shared and with whom.

## 8. Communications awareness

The movement workspace should track:

- mobile coverage;
- radio coverage;
- satellite communications where configured;
- internet availability;
- known outages;
- power availability;
- charging points;
- public communication centres;
- fallback communication options.

The user should be able to download an offline communications card containing:

- emergency numbers;
- local contacts;
- radio channels where appropriate and authorised;
- medical contacts;
- embassy or consular contacts;
- organisation contacts;
- fallback instructions;
- last known connectivity information.

## 9. Offline route packs

Before departure, users should be able to create an encrypted offline package containing:

- map tiles where licensed;
- route;
- alternate routes;
- road conditions;
- source snapshots;
- official advisories;
- service locations;
- emergency contacts;
- check-in schedule;
- local-language instructions;
- cached reports;
- last update time;
- data-age warnings.

The package should remain useful without network access and should synchronise new information when connectivity returns.

## 10. Low-bandwidth operation

The movement interface must work on unreliable connections.

Required features:

- text-first mode;
- compressed maps;
- optional image and video loading;
- small alert payloads;
- queued check-ins;
- resumable downloads;
- SMS or email gateway where configured;
- local cache;
- delayed upload;
- battery-saving mode;
- Wi-Fi-only media;
- manual refresh;
- explicit sync status.

## 11. Route-change alerts

Users may configure alerts for:

- new incident near the route;
- reported roadblock;
- checkpoint status change;
- crossing closure;
- new official warning;
- hospital or shelter closure;
- communications outage;
- weather threat;
- flood or fire;
- new public report of armed activity;
- contradiction between sources;
- information becoming stale;
- missed convoy check-in.

Every alert should include:

- what changed;
- location;
- time;
- source;
- confidence;
- route segment affected;
- original evidence;
- recommended verification action;
- whether an alternative route exists.

## 12. Community and field reports

Users in the area may submit:

- road conditions;
- roadblocks;
- damaged infrastructure;
- service availability;
- security incidents;
- medical needs;
- shelter capacity;
- supply availability;
- communications status;
- eyewitness observations;
- images;
- video;
- audio;
- documents.

Reports must be labelled as:

- unverified;
- reported by one source;
- corroborated;
- officially confirmed;
- disputed;
- outdated;
- resolved;
- retracted.

A report must not become an official warning automatically.

## 13. Verification

Synoptic should compare route information against:

- official advisories;
- humanitarian organisations;
- local public reporting;
- multiple independent sources;
- mapping data;
- weather and hazard feeds;
- user reports;
- historical conditions;
- source updates.

It should detect when multiple reports are copied from the same origin.

It should show:

- independent source count;
- source types;
- time consistency;
- geographic consistency;
- contradictions;
- first report;
- latest confirmation;
- stale data;
- missing coverage.

## 14. Team coordination

Authorised organisations may use a private movement workspace with:

- role-based access;
- team roster;
- route ownership;
- movement approval;
- check-in monitoring;
- incident logging;
- emergency escalation;
- secure notes;
- task assignments;
- audit history;
- exportable movement record.

Suggested roles:

- movement coordinator;
- team leader;
- driver;
- medical lead;
- security adviser;
- dispatcher;
- reviewer;
- observer.

The system should not expose team movement data publicly.

## 15. Incident logging during movement

A team member should be able to record:

- time;
- route segment;
- approximate location;
- incident type;
- description;
- media;
- affected people;
- road status;
- service status;
- immediate needs;
- follow-up action;
- confidence.

The record should work offline and sync later.

After the movement, the team can generate:

- incident timeline;
- route history;
- source and evidence package;
- lessons learned;
- road condition report;
- humanitarian access report;
- follow-up tasks.

## 16. Language and accessibility

Movement safety should support:

- local-language alerts;
- original-language display;
- translation;
- voice input;
- text-to-speech;
- captions;
- large text;
- high contrast;
- simple controls;
- screen readers;
- offline language packs;
- icons paired with text.

Translated alerts must retain the original alert.

## 17. Private and secure operation

Movement workspaces should support:

- encryption;
- MFA;
- hardware keys;
- scoped access;
- revocable sessions;
- device management;
- encrypted local cache;
- secure exports;
- remote cache deletion where available;
- no third-party analytics;
- configurable location precision;
- explicit sharing controls.

The platform must show users when location, route, or check-in data is being shared.

## 18. Safety boundaries

Synoptic may provide public-source situational awareness and humanitarian movement support.

It must not provide:

- target selection;
- strike planning;
- combat movement;
- engagement recommendations;
- real-time tactical unit tracking;
- weapon employment;
- interception planning;
- assistance evading detection during combat;
- unauthorised restricted-source access.

## 19. Completion criteria

Humanitarian Movement Safety is complete when a user can:

1. define a movement plan;
2. load the route and destination;
3. see current public information around the route;
4. identify reported roadblocks and closures;
5. see recent conflict and hazard reports;
6. inspect public reports of armed presence with timestamps and confidence;
7. compare alternate routes;
8. find hospitals, shelters, aid, fuel, water, and communications;
9. download an encrypted offline route pack;
10. receive low-bandwidth route-change alerts;
11. submit delayed field reports;
12. use scheduled check-ins;
13. coordinate privately with an authorised team;
14. generate a post-movement evidence and incident report;
15. understand exactly what is known, stale, uncertain, or missing.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.
