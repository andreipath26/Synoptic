# Access Resilience and Censorship Resistance

Synoptic should remain useful when a user's network, region, ISP, institution, or government blocks or filters information.

This is an access-resilience requirement, not a single-provider feature.

## Objective

When a source is inaccessible from the user's current network, Synoptic should:

- detect that access is restricted;
- explain what failed;
- try an available authorised alternative route;
- use alternate official sources or mirrors;
- preserve previously collected evidence;
- keep collecting through a user-controlled remote collector where configured;
- avoid exposing the user's research interests unnecessarily.

Synoptic should never pretend that a source was successfully checked when it was not.

## User-controlled access routes

A user may configure one or more egress routes:

- direct connection;
- HTTP proxy;
- HTTPS proxy;
- SOCKS5 proxy;
- user-owned VPN;
- user-owned remote collector;
- Tor routing where appropriate;
- a self-hosted relay;
- a trusted server in another region;
- an organisation's approved gateway;
- local network access;
- delayed synchronisation from another device.

The user must explicitly enable these routes. Synoptic should not silently route data through an unknown third party.

## Remote collectors

A remote collector is a Synoptic worker deployed by the user on another network or server.

It can:

1. fetch an authorised source;
2. normalise the result;
3. encrypt the observation;
4. send only the required data to the user's Synoptic instance;
5. optionally discard the raw response after processing.

The collector should not need access to the user's complete workspace. It should receive only the source jobs assigned to it.

Possible deployments:

- a second home connection;
- a trusted friend's server;
- a VPS;
- a work or research institution's approved server;
- a self-hosted machine in another country;
- a mobile device acting as a temporary collector.

## Alternate-source resolution

When a source is blocked, Synoptic can look for:

- the same publisher's alternate domain;
- an official regional domain;
- an official RSS or Atom endpoint;
- a public API;
- a publisher's podcast or video feed;
- a public mirror operated by the same organisation;
- an official social or federated account;
- a public archive where use is permitted;
- a different primary source reporting the same event;
- a user-provided copy or local file.

Alternate sources must be labelled clearly. Synoptic must never silently present a different source as if it were the original.

## Censorship detection

The source-health system should distinguish ordinary failure from likely network restriction.

Useful signals include:

- DNS resolution failure;
- connection timeout;
- connection reset;
- HTTP block page;
- TLS interception or certificate mismatch;
- region-specific response;
- different results from configured collectors;
- robots or permission denial;
- authentication failure;
- provider outage;
- rate limiting;
- malformed source.

The UI should show:

- direct route status;
- alternative route status;
- last successful observation;
- failure reason;
- timestamp;
- collector used;
- whether the content may be stale.

Detection must be conservative. A failed request is not automatically proof of censorship.

## Privacy

Access resilience can expose sensitive information if implemented badly.

Requirements:

- do not log full URLs by default;
- do not log user queries in relay infrastructure;
- minimise collector metadata;
- encrypt collector-to-server communication;
- rotate collector credentials;
- support one-time or scoped collector tokens;
- isolate users and workspaces;
- keep API keys in the user's secret store;
- make telemetry opt-in;
- show which route was used;
- allow the user to delete route history;
- avoid centralised lists of what every user is researching.

## Local-first fallback

When no route is available, Synoptic should continue to provide:

- previously collected items;
- local files;
- cached metadata;
- saved evidence;
- downloaded material the user is authorised to retain;
- local search;
- local timelines;
- notes and annotations;
- exports;
- manually imported sources.

The system should make staleness visible instead of hiding it.

## Live media resilience

For live sources, Synoptic can support:

- alternative official player URLs;
- official regional endpoints;
- audio-only alternatives;
- radio alternatives;
- captions or transcript feeds;
- official social live feeds;
- user-configured remote collectors;
- fallback broadcasters;
- schedule and status information.

Synoptic should not bypass DRM, pirate streams, remove paywalls, defeat authentication, or redistribute a broadcaster's stream without permission.

## Content integrity

A remote route or alternate source must not weaken evidence integrity.

Each observation should record:

- source URL;
- collector identity;
- route type;
- collection timestamp;
- response timestamp;
- content hash;
- parser version;
- whether the content was complete or partial;
- whether it came from an alternate source;
- whether it was verified against another observation.

If two routes return different content, Synoptic should preserve both observations and flag the difference.

## Operational modes

### Direct mode

Use the user's normal network. This is the default.

### Privacy route mode

Use a user-configured proxy or privacy network for selected sources.

### Remote collector mode

Assign blocked or region-sensitive sources to a user-owned collector.

### Resilient mode

Try the configured route set in priority order, record failures, and use approved alternatives.

### Offline mode

Use local evidence, cached items, and delayed synchronisation.

The user should be able to choose the mode globally or per source.

## User experience

When a source is blocked, show a useful message:

- Source unavailable through the direct route.
- Last successful collection: time.
- Alternative route available: yes/no.
- Alternate source available: yes/no.
- Content currently displayed: current/stale/partial.
- Action: retry, use collector, add proxy, open official page, or add alternative source.

Do not turn access failures into unexplained blank panels.

## Legal and safety boundary

Synoptic may help users reach information through user-controlled, authorised, and lawful routes.

It must not:

- break DRM;
- defeat authentication;
- steal or reuse credentials;
- bypass paid access without permission;
- pirate broadcasts;
- exploit network infrastructure;
- conceal unauthorised activity;
- launch uncontrolled proxies;
- perform covert mass scraping;
- redistribute content against its licence.

The platform should provide transparency, user control, and source attribution while reducing unnecessary dependence on a single network route.

## Acceptance criteria

Access resilience is successful when:

1. a blocked source is detected and clearly labelled;
2. the user can configure an authorised alternative route;
3. a remote collector can fetch selected sources;
4. the user's complete workspace is not exposed to the collector;
5. alternate sources are clearly distinguished;
6. cached evidence remains searchable offline;
7. route and source health are visible;
8. the system never claims to have current data when it only has stale data;
9. content integrity is preserved across routes;
10. no DRM, authentication, paywall, or unauthorised broadcast bypass is required.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.
