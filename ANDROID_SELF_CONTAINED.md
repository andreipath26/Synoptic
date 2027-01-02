# Android implementation: standalone Synoptic

Synoptic must be usable on Android without requiring a server. The Android
application is therefore a local-first client with its own working data store,
source collection, parsing, search, evidence, and workflow capabilities.

## Required operating modes

1. **Standalone mode** — the application runs by itself, stores data locally,
   collects directly from configured public sources when connectivity exists,
   imports local files and media, and remains useful with no Synoptic server.
2. **Optional sync mode** — a user may connect to a self-hosted Synoptic server
   later to synchronize selected workspaces, sources, evidence, and reports.
   Sync is an addition, never a prerequisite.
3. **Offline mode** — cached source results, evidence, timelines, claims,
   geospatial metadata, and field notes remain searchable without connectivity.

## Local capabilities

- SQLite database owned by the Android app.
- Background source refresh using Android WorkManager, with retry and battery
  and network constraints.
- Free-first RSS/Atom, JSON, XML/CAP, webpage, public dataset, and file
  ingestion using the same source contract as the server.
- Local FTS search, filters, claims, evidence locations, annotations, graph
  relationships, incident suggestions, and timeline views.
- Local media metadata, captions/transcripts, document extraction, and bounded
  geospatial parsing without inventing coordinates.
- Follow, research, incident, field, and idea workflows stored locally.
- Import/export of portable workspace bundles for backup or later sync.
- Optional on-device small-model assistance only; core collection and search
  must work without an AI model or API key.

## Boundary with the server

The Python/FastAPI application remains the headless and desktop/server runtime.
The Android implementation should share the data model, source metadata,
evidence semantics, and API-compatible export format, but it must not embed a
mandatory server process or require a network round trip for local actions.

Heavy or optional operations—large crawls, scheduled collection for many
sources, remote collaboration, and server-side model execution—may be offered
by a connected server. Their absence must not disable the standalone mobile
application.

## Recommended implementation shape

- Kotlin and Jetpack Compose for the native Android shell.
- Room/SQLite for local persistence and FTS.
- WorkManager for refresh and resumable background jobs.
- Kotlin serialization for portable records and sync envelopes.
- A small shared contract layer derived from the server schemas; no duplicated
  cloud-only business requirement.
- Same Command Center, Research Desk, and Modular World View concepts, adapted
  for phone and tablet layouts rather than replacing the desktop UI.

## Acceptance conditions

- Fresh install opens into a usable empty workspace without a server URL.
- A user can add a public source, refresh it, search results, open the original
  source page, and inspect evidence while offline after caching.
- A user can import a document or media file, create a claim or field note,
  and export the workspace with no server.
- Network loss does not delete local data or disable existing workflows.
- Server connection is optional and can be configured or removed at any time.
