# Live Source and Streaming Model

Al Jazeera is an example of a live broadcaster, not a Synoptic-specific dependency.

Synoptic should support live sources from any provider when the stream is publicly accessible or the user has authorised access.

## Supported live-source types

- official broadcaster live pages;
- official embedded players;
- HLS streams;
- MPEG-DASH streams;
- WebRTC streams;
- RTMP or SRT sources where a compatible server-side gateway is configured;
- YouTube Live;
- Twitch;
- public community streams;
- public radio streams;
- podcasts and live audio;
- webcams;
- user-owned cameras;
- user-provided authenticated streams;
- local network streams;
- event livestreams;
- government and public-service streams.

## Generic live-source configuration

A live source should contain:

- provider name;
- channel or stream name;
- official page URL;
- player or embed URL;
- direct manifest URL when permitted;
- protocol;
- modality;
- language;
- region availability;
- authentication method;
- DRM requirement;
- captions;
- programme schedule or EPG;
- thumbnail;
- current status;
- fallback sources;
- user notes;
- terms and access notes.

## Playback strategy

Synoptic should use the least invasive supported method:

1. authorised official embed;
2. official player page;
3. browser playback of a permitted HLS/DASH/WebRTC stream;
4. authenticated user-provided stream;
5. external-link fallback when embedding or playback is unavailable.

Synoptic must not automatically copy, record, proxy, restream, scrape, or redistribute third-party broadcasts.

A live source that is geo-blocked, DRM-protected, login-protected, or not authorised for embedding should open through the provider's official page or be marked unavailable. Users may provide their own credentials or stream URL where they have the right to do so.

## Live-source registry

The platform should maintain a connector registry rather than hard-coding one broadcaster.

Examples of registry entries:

- international news broadcaster;
- national public broadcaster;
- regional broadcaster;
- financial news channel;
- technology event stream;
- scientific conference;
- sports or cultural event;
- emergency/public-service channel;
- local webcam;
- community stream;
- radio station;
- user-owned camera.

The user can add a provider by:

- selecting a known provider;
- pasting an official live page;
- pasting an authorised stream URL;
- importing a playlist or channel;
- adding credentials;
- creating a custom connector.

## Dashboard behavior

The live panel should support:

- multiple simultaneous live sources;
- one primary source;
- source switching;
- picture-in-picture;
- audio-only mode;
- captions;
- schedule;
- current programme;
- next programme;
- stream health;
- region/access status;
- source provenance;
- open official page;
- user enable/disable;
- fallback source selection.

The user may create a live-source group such as:

- World News;
- Local News;
- Financial Markets;
- Technology;
- Science;
- Emergency Services;
- Sports;
- Custom.

## Live stream and monitoring relationship

A live stream is not only a video tile.

When permitted, Synoptic can separately collect:

- programme metadata;
- captions;
- transcripts;
- timestamped events;
- links from the official page;
- related articles;
- schedule changes;
- stream availability;
- user-created notes.

The stream remains the live source. Derived transcripts, events, and notes become searchable observations linked to timestamps.

## Free-first operation

The live-source layer must work without paid data providers when users supply public official streams or public live pages.

Paid services may be added for:

- commercial stream directories;
- premium channels;
- authenticated enterprise streams;
- hosted transcription;
- translation;
- caption generation;
- archive access;
- media intelligence.

Paid services must remain optional.

## Important limitation

“Any live source” means Synoptic should have a generic mechanism for any compatible, accessible, and authorised source. It cannot guarantee playback for a stream that is:

- not publicly accessible;
- geo-restricted;
- DRM-protected without a supported licence;
- blocked by the provider;
- available only inside a proprietary application;
- prohibited from embedding or automated access.

In those cases Synoptic should show the source, explain the limitation, and provide the official fallback link.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.
