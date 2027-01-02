# Synoptic — Live Spatial Planning and Routing

## Product decision

Synoptic will provide live spatial planning and route-awareness for journalists, humanitarian teams, emergency responders, researchers, travelers, field workers, and other authorized users who need to understand changing conditions around a journey.

This is a decision-support capability. It is not a tactical combat, targeting, weapons, interception, or engagement system, and it must never claim that a route is guaranteed safe.

## Core capabilities

### Movement plans

- origin, destination, waypoints, route segments, and alternate destinations;
- route profile: driving, walking, or cycling;
- departure and expected-arrival times;
- vehicle, convoy, cargo, fuel, medical, accessibility, and communications constraints;
- permitted roads/crossings and areas to avoid;
- emergency contacts, team members, and check-in schedules;
- private workspace ownership and access control.

### Route calculation

- real road geometry from an OSRM-compatible backend;
- free public routing by default through `SYNOPTIC_ROUTING_URL`;
- self-hosted OSRM, GraphHopper, or Valhalla compatibility through the same adapter boundary;
- distance, estimated duration, legs, steps, and GeoJSON geometry;
- alternate routes when the backend supports them;
- route persistence and refresh;
- explicit provider/backend provenance;
- honest failure when no routing backend is reachable;
- no invented straight-line route presented as navigable.

### Live route-awareness layers

The route view will overlay source-backed observations including:

- roadblocks and checkpoints;
- road and bridge closures;
- damaged, flooded, or blocked routes;
- border and crossing status;
- public incidents, explosions, attacks, crime, unrest, and abduction warnings;
- publicly reported armed presence or faction activity;
- official advisories and humanitarian access restrictions;
- fires, floods, earthquakes, storms, and other hazards;
- disease and public-health incidents;
- power, water, fuel, and communications availability;
- hospitals, clinics, shelters, aid points, and supply locations;
- weather and severe-weather warnings.

Every layer must expose source, event/publication time, collection time, last verification, freshness, confidence, geographic precision, status, and limitations.

### Route alternatives and explanations

- compare primary and alternate routes;
- show route distance and duration differences;
- identify affected route segments;
- explain why an option was included, excluded, or flagged;
- account for closures, hazards, vehicle limits, fuel range, medical access, communications, weather, border status, and humanitarian access when the required data exists;
- label alternatives as information-based options, never safety guarantees.

### Live change detection

Users will be able to receive route updates for:

- new incidents near a route;
- roadblock, checkpoint, border, road, or bridge changes;
- new official warnings;
- service-point closures;
- communications, power, or water outages;
- weather, fire, flood, or health threats;
- new public reports of armed activity;
- contradictory reports;
- stale route information;
- missed check-ins.

Each update must show what changed, the affected route segment, source evidence, event time, collection time, confidence, freshness, contradiction state, and whether an alternative exists.

### Situational-awareness briefs

Synoptic will generate cited briefs containing route overview, current conditions, recent changes, hazards, incidents, road and border status, services, communications, weather, advisories, alternatives, source diversity, contradictions, data gaps, unresolved questions, emergency contacts, and verification steps.

## Geospatial implementation

- MapLibre-compatible frontend;
- OpenStreetMap with attribution and licensing compliance;
- GeoJSON interchange;
- route lines, markers, tracks, polygons, and uncertainty visualization;
- country, language, source, time, and layer filters;
- cached geocoding;
- low-volume user-triggered Nominatim use;
- targeted Overpass queries;
- self-hosted or downloadable regional datasets for larger use;
- vector/raster tiles and offline tile packages;
- GPX, KML, CSV, and GeoJSON import/export;
- no precise coordinate invented from vague evidence.

## Offline and low-bandwidth operation

Offline route packs will eventually contain licensed map tiles, primary and alternate routes, route conditions, cached incidents and advisories, service locations, emergency contacts, check-in schedules, local-language instructions, source snapshots, update timestamps, and data-age warnings.

The platform will support text-first mode, compressed maps, optional media, queued reports/check-ins, resumable downloads, encrypted local caches, delayed uploads, battery-saving mode, Wi-Fi-only media, manual refresh, explicit synchronization state, conflict-aware replay, and low-bandwidth alerts.

## Field and team operations

- scheduled departure, checkpoint, and arrival confirmations;
- timed check-ins and missed-check-in escalation;
- emergency-contact notification when configured;
- text, voice, image, video, and incident-note check-ins;
- exact, approximate, named-place, route-segment, or hidden location sharing;
- offline queueing and delayed synchronization;
- private team coordination, roles, and permissions;
- route ownership and movement approval;
- incident logging and post-movement evidence packages.

## Source resilience

Route awareness will combine independent sources, alternate official sources, user-configured relays or remote collectors, delayed synchronization, cached evidence, alternate broadcasters, and source-health monitoring. It will record retrieval routes and content hashes and will never describe stale information as current.

## Safety boundaries

The implementation excludes target selection, strike planning, combat-route optimization, engagement advice, real-time tactical-unit tracking, weapons employment, interception planning, attack timing, battlefield command and control, and assistance evading detection during combat.

The system must protect movement data with workspace permissions, encryption options, revocable access, configurable precision, secure exports, and explicit sharing indicators. Current user location must never be published automatically.

## Current implementation slice

Implemented in this batch:

- free OSRM-compatible route adapter;
- configurable routing backend through `SYNOPTIC_ROUTING_URL`;
- driving, walking, and cycling profiles;
- persisted planned routes;
- route geometry, distance, duration, legs, and alternatives;
- route refresh;
- source-backed awareness overlays along route geometry;
- persisted route updates;
- route-awareness API responses with source markers and distances;
- explicit routing-backend failure responses;
- tests for route normalization, provider parsing, persistence, refresh, and awareness.

Still tracked for later implementation:

- complete live road/service/hazard connector coverage;
- layer controls and MapLibre route rendering in the frontend;
- route constraints and route scoring;
- GPX/KML/shapefile support;
- offline map tiles and encrypted route packs;
- resumable route-pack synchronization;
- check-in scheduling and missed-check-in escalation;
- team coordination and movement approvals;
- automatic route-change notification delivery;
- full alternate-route comparison UI.
