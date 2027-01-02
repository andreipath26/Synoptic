# Source Discovery and First-Run Experience

## Product requirement

Synoptic must automatically discover and assemble relevant sources and material based on what a user wants to follow or research.

The user should not need to know the names of feeds, publishers, APIs, channels, or databases before getting started.

The user can say:

- “Keep me updated on battery technology.”
- “Research this incident.”
- “Follow AI coding tools.”
- “Track what is happening in my city.”
- “Follow this scientific field.”
- “Watch this company and its competitors.”
- “Research this idea across articles, videos, podcasts, and papers.”

Synoptic translates that request into a transparent monitoring and research configuration.

## Intent-to-source discovery

When the user defines a subject, Synoptic should:

1. identify the subject type;
2. extract topics, entities, locations, dates, and relationships;
3. expand terminology with synonyms, abbreviations, translations, and related concepts;
4. identify useful source classes;
5. discover candidate sources;
6. score candidates for relevance, authority, freshness, diversity, accessibility, and duplication;
7. automatically add safe high-confidence sources;
8. recommend uncertain sources for user approval;
9. show the user what was added and why;
10. begin collection immediately.

The system must never silently add opaque or paid sources.

Each discovered source should show:

- name;
- URL;
- source type;
- modality;
- language;
- geographic scope;
- reason it was selected;
- expected update frequency;
- access requirements;
- licensing or availability notes;
- whether it is automatically followed or awaiting approval.

## Discovery layers

### Layer 1: direct source discovery

- RSS and Atom autodiscovery;
- HTML link tags;
- sitemap discovery;
- JSON feeds;
- podcast feeds;
- YouTube channels and playlists;
- public publisher pages;
- official organisation pages;
- public repository pages;
- public scientific repositories;
- government portals;
- public datasets.

### Layer 2: source catalogs

Synoptic can maintain an editable catalog of public sources organised by:

- topic;
- country;
- language;
- source type;
- modality;
- organisation;
- field;
- reliability metadata;
- update frequency.

The catalog must be inspectable, exportable, and replaceable. It must not be the only way to use Synoptic.

### Layer 3: public search and indexes

Optional connectors may use:

- public search feeds;
- news indexes;
- web search APIs;
- academic indexes;
- repository search;
- video search;
- podcast search;
- user-provided search providers.

Paid search providers must be optional. The free baseline should still discover sources through direct URLs, public feeds, catalogs, and source-provided links.

### Layer 4: related-source discovery

Once a user follows a source, Synoptic can identify:

- linked sources;
- cited sources;
- referenced organisations;
- related feeds;
- related channels;
- related podcasts;
- related repositories;
- recurring authors;
- related terminology.

The user should be able to accept or reject these suggestions.

### Layer 5: user-provided material

Users can supply:

- a URL;
- a file;
- a folder;
- a feed;
- a channel;
- a newsletter;
- an API;
- a repository;
- a webhook;
- a live source;
- a note or question.

User-provided material has priority over automatic discovery.

## Source selection and ranking

Source ranking should consider:

- direct relevance to the user's request;
- authority and first-party status;
- source transparency;
- geographic and language relevance;
- freshness;
- update frequency;
- source stability;
- duplicate coverage;
- diversity of perspectives;
- accessibility;
- licensing and access constraints;
- user feedback;
- previous usefulness.

No single source should dominate an automatically created workspace merely because it publishes frequently.

The system should deliberately include a useful mixture of:

- first-party sources;
- specialist sources;
- independent reporting;
- primary documents;
- research sources;
- local sources;
- different geographic perspectives where applicable.

## First-run experience

On first launch, Synoptic should show useful information immediately while still asking the user what they care about.

### Step 1: useful default

Create a temporary or permanent starter workspace called **World Now**.

It contains:

- major current global events;
- a continuously updated world activity feed;
- important developments by region;
- source diversity indicators;
- a live media panel;
- a short explanation of how events were ranked;
- a clear link to customise or replace the workspace.

### Step 2: personalisation

Ask the user what they want to follow:

- subjects;
- locations;
- languages;
- fields;
- organisations;
- people;
- technologies;
- projects;
- incidents;
- preferred source types;
- preferred media types;
- update frequency;
- alert intensity.

The user can skip this and continue with World Now.

### Step 3: automatic source assembly

Synoptic discovers and adds an initial source set based on the user's answers.

The user sees a review screen:

- sources automatically selected;
- sources recommended;
- sources requiring credentials;
- sources unavailable in the user's region;
- paid providers, clearly marked;
- free alternatives;
- source diversity summary.

### Step 4: first collection

Synoptic begins collecting immediately and shows:

- collection progress;
- active sources;
- source failures;
- first matching items;
- why each item was selected;
- when the next update will occur.

## World Now event ranking

“Most important events in the world” must not be treated as an unexplained editorial truth.

The default ranking should combine signals such as:

- recency;
- number of independent sources;
- source authority;
- geographic impact;
- number of affected entities;
- event velocity;
- official confirmations;
- persistence across time;
- user locale;
- source diversity;
- public-interest indicators;
- corroboration;
- uncertainty.

The UI must label this as a generated ranking and allow the user to change the weighting.

The default view should include regional diversity so that the most frequently published English-language stories do not completely define the world view.

Possible default sections:

- World overview;
- Europe;
- Middle East;
- Africa;
- Asia-Pacific;
- Americas;
- Economy and markets;
- Science and technology;
- Climate and environment;
- Health;
- Culture and society.

The user can remove, reorder, rename, or replace every section.

## Live media

The first-run dashboard may include a live media panel, but Synoptic must treat live video and audio as external sources with their own rights and availability.

For an official broadcaster such as Al Jazeera, the safest default behavior is:

- link to the broadcaster's official live page;
- use an officially authorised player or embed only where permitted;
- preserve the source identity and branding;
- show regional availability;
- do not copy, restream, record, scrape, or redistribute the broadcast;
- do not assume the stream is available in every country;
- provide alternative official live sources where available;
- allow the user to remove or replace the live source.

Al Jazeera currently provides an official live page and a separate live audio page, but its terms restrict unauthorised copying, scraping, redistribution, and framing. Synoptic should therefore use an official link or explicitly authorised integration rather than attempting to proxy or restream the broadcast.

The live panel should support a generic provider model:

- provider name;
- official URL;
- player/embed URL only when authorised;
- modality;
- language;
- region availability;
- current status;
- schedule;
- fallback sources;
- user enable/disable state.

A default source such as Al Jazeera is an example of a useful starter source, not a permanent editorial commitment or a product dependency.

## Default source diversity

World Now should not depend on one broadcaster.

A balanced starter configuration should be able to include:

- international broadcasters;
- public broadcasters;
- official government and institutional sources;
- wire and press sources where accessible;
- regional publishers;
- local sources;
- scientific and data sources;
- public emergency and weather services;
- official live audio/video sources.

Some sources may be unavailable because of licensing, geography, paywalls, or API requirements. Synoptic should show this clearly and offer alternatives.

## Automatic follow after discovery

When the user accepts a source set, Synoptic creates a follow configuration with:

- generated query;
- source list;
- topic list;
- entity list;
- location list;
- exclusions;
- modality preferences;
- alert rules;
- update schedule;
- source-discovery history.

The user can edit every part of it.

Automatic discovery should remain active. If Synoptic finds a strong new source later, it should recommend it instead of silently subscribing unless the user has explicitly enabled automatic source addition.

## Failure behavior

If automatic discovery cannot find enough sources:

- explain what was searched;
- show the sources that were found;
- identify missing source classes;
- offer manual URL/feed entry;
- suggest optional provider keys;
- keep the workspace functional with the available sources.

If one source fails:

- preserve existing data;
- mark the source degraded;
- retry according to policy;
- show the failure;
- continue processing every other source.

## Acceptance criteria

The first-run experience is successful when a user can:

1. open Synoptic and see a useful global overview;
2. watch or open an official live source;
3. describe a subject in natural language;
4. receive automatically discovered source recommendations;
5. understand why each source was chosen;
6. start collecting without a paid account or API key;
7. customise the source set;
8. follow the subject continuously;
9. switch into research mode;
10. inspect the original evidence behind every important result.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.
