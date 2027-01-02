# Synoptic Source Model

Synoptic must support any source type that can provide information. RSS is only one connector, not the product's underlying assumption.

## Source principle

A source is anything that can produce observable information over time or on demand:

- text;
- web pages;
- feeds;
- video;
- audio;
- images;
- documents;
- structured data;
- software repositories;
- social/federated content;
- live streams;
- local files;
- user notes and submissions.

Every source must pass through a common pipeline while retaining modality-specific metadata and evidence.

## Source families

### Text and web

- RSS and Atom;
- JSON feeds;
- HTML pages;
- sitemaps;
- press-release pages;
- blogs;
- documentation;
- public forums;
- newsletters;
- email;
- user-pasted URLs;
- webpage change monitors.

### Video

- YouTube channels, playlists, and individual videos;
- Vimeo and other public video platforms;
- livestream metadata;
- public video RSS feeds;
- user-uploaded video files;
- local folders;
- webcam or network streams where explicitly configured;
- recorded meetings and presentations;
- public archives.

Video ingestion should be layered:

1. collect metadata, title, description, creator, URL, publication time, and tags;
2. obtain captions or transcripts when available;
3. optionally run local speech-to-text;
4. split transcripts into timestamped segments;
5. optionally extract keyframes;
6. optionally run OCR on keyframes;
7. optionally identify scenes, objects, locations, and named entities;
8. index transcript segments and visual evidence;
9. link every finding to the video timestamp and original source.

Synoptic should not need to download or redistribute the entire video to be useful. Metadata, permitted captions, user-provided files, local analysis, and timestamped links should be supported independently.

### Audio

- podcasts;
- radio and public audio feeds;
- YouTube audio;
- recorded meetings;
- local audio files;
- public livestream audio;
- user-provided recordings.

Audio processing can include metadata, transcript, speaker segments, timestamps, topics, entities, and searchable quotations.

### Images

- image pages;
- image galleries;
- public image feeds;
- uploaded images;
- screenshots;
- scanned documents;
- local folders;
- thumbnails and previews.

Image processing can include OCR, captions, EXIF metadata, perceptual hashes, visual similarity, detected entities, and links back to the original.

### Documents and files

- PDF;
- Markdown;
- plain text;
- Word and OpenDocument files;
- spreadsheets;
- presentations;
- archives;
- local folders;
- network-mounted folders;
- exported chat histories;
- user notes.

The original file, extracted text, metadata, page/slide/sheet location, and derived analysis must remain linked.

### Structured and machine sources

- REST and GraphQL APIs;
- JSON and XML;
- CSV and spreadsheet feeds;
- public datasets;
- databases;
- Git repositories;
- GitHub/GitLab/Forgejo events;
- webhooks;
- calendars;
- task systems;
- observability systems;
- custom scripts.

Structured sources should preserve the original payload, schema/version, request time, and record-level provenance.

### Social and federated sources

- Mastodon;
- Bluesky;
- Reddit;
- public Telegram channels;
- public Facebook pages;
- public community sites;
- ActivityPub;
- other platforms through official APIs or user-provided credentials.

Platform terms, authentication, rate limits, privacy, and deletion behavior must be handled per connector.

### Live sources

Later versions may support:

- live video;
- live audio;
- network streams;
- telemetry;
- event/webhook streams;
- continuously changing pages.

Live sources should produce time-windowed observations rather than pretending that a stream is one permanent document.

## Common source contract

Every connector must implement a common contract:

- source identity;
- source type and modality;
- configuration;
- authentication method;
- fetch or subscription operation;
- rate-limit behavior;
- last successful observation;
- failure status;
- raw observation storage;
- normalised item output;
- provenance;
- deletion/update behavior;
- licensing and access notes;
- health metrics.

A connector may produce one or more normalised items. For example:

- one video can produce metadata, transcript segments, keyframes, and detected events;
- one PDF can produce pages, tables, figures, and text sections;
- one API response can produce hundreds of records;
- one live stream can produce time-windowed observations.

## Common evidence model

Every derived result must link to its evidence:

- URL;
- file ID;
- video timestamp;
- audio timestamp;
- page number;
- slide number;
- spreadsheet cell or range;
- API record ID;
- repository commit or issue;
- image region where available;
- collection time;
- transformation used.

This lets a user inspect the original material instead of trusting an unexplained summary.

## Free-first source policy

The free baseline should support:

- public RSS/Atom;
- public web pages;
- public sitemaps;
- public video metadata and feeds;
- permitted captions;
- local video/audio/image/document files;
- local speech-to-text and OCR where available;
- public repositories;
- public datasets;
- manual URLs and uploads;
- webhooks and user-controlled scripts.

Optional credentials may unlock:

- commercial APIs;
- platform APIs;
- premium transcripts;
- hosted speech-to-text;
- hosted OCR;
- hosted vision models;
- licensed databases;
- paid search indexes;
- specialist data feeds.

Paid services must expand coverage or convenience, not be required for the platform to function.

## UI implications

The source manager must allow users to add:

- a URL;
- a feed;
- a channel;
- a playlist;
- a podcast;
- an email address;
- a file or folder;
- an API;
- a repository;
- a webhook;
- a live stream;
- a custom connector.

The dashboard should identify the modality of each item with clear icons and filters:

- text;
- video;
- audio;
- image;
- document;
- structured record;
- live observation.

The same workspace can combine all modalities. A user should be able to ask for:

- every new article and video about a topic;
- changes in a website and a repository;
- new podcast episodes with matching transcript segments;
- video evidence related to an event;
- updates across documents, APIs, and social sources;
- a timeline combining text, audio, video, and structured observations.

## Implementation order

1. Keep the existing RSS and webpage connectors.
2. Generalise the connector and observation interfaces.
3. Add source type and modality metadata.
4. Add local document ingestion.
5. Add YouTube/public video metadata and transcript ingestion.
6. Add audio and local media transcription.
7. Add image OCR and metadata extraction.
8. Add repository and API connectors.
9. Add live-source abstractions.
10. Add modality-aware dashboard filters and evidence views.

Synoptic is an information aggregation platform, not an RSS reader with extra buttons.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.

## Sequence status

Any phases, batches, implementation orders, or rollout sequences written in this supporting document are historical or subject-specific source material. The only active implementation sequence is in [ROADMAP.md](ROADMAP.md).