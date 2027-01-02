# Workflow and geospatial implementation audit

Audit date: 2027-01-01

Scope: reconcile the documented Follow, Research, Incident, Field, Idea, and
geospatial requirements against the current checkout. This audit intentionally
does not modify application code.

## Evidence reviewed

- `AGENTS.md`
- `README.md`
- `BRAINSTORMING.md`
- `CAPABILITIES_AND_PRODUCT_PILLARS.md`
- `CONFLICT_SITUATIONAL_AWARENESS.md`
- `DASHBOARD_MODES.md`
- `DISCOVERY_AND_FIRST_RUN.md`
- `FIELD_AND_EMERGENCY_MODE.md`
- `HUMANITARIAN_MOVEMENT_SAFETY.md`
- `OSINT_CAPABILITIES.md`
- `PLATFORM_COMPLETION_SPEC.md`
- `RESEARCH_AND_TRACKING.md`
- `SOURCE_MODEL.md`
- `ACCESS_RESILIENCE.md`
- `PROFILE_ROADMAP.md`
- current `app/main.py`, `app/db.py`, `app/schemas.py`, and `app/services/*`
- relevant tests under `tests/`

## Current status

| Area | Audited status | Evidence in the checkout | Explicitly incomplete |
|---|---|---|---|
| Follow | Partial | `follows` table plus create/list/get/link/task APIs, status, scope, config, workspace topics, source refresh intervals, and a command parser | No entity/location rule execution, alert policy, retention, or automatic follow collection lifecycle |
| Research | Partial | `research_projects` table plus create/list/get/link/task APIs; research questions, packets, claims, annotations, evidence locations, graph, timeline, and source comparison routes | No hypothesis model, report drafts, review workspace, or project automation/export workflow |
| Incident | Partial | `incidents` table plus create/list/get/link/task APIs with status, dates, and assessment; deterministic clusters and `/incidents/suggestions` produce explainable review candidates | No reviewed chronology, incident-specific corroboration workflow, automatic state transitions, or state-change history |
| Field | Partial | `field_tracks` table plus create/list/get/link/task APIs with status and config | No low-bandwidth/offline data layer, queued reports, service layers, route status, or field report lifecycle |
| Idea | Partial | `idea_tracks` table plus create/list/get/link/task APIs with status and config | No concept/argument/proposal/terminology model or idea-specific workflow |
| Shared evidence | Partial | Workspace items, raw observations, provenance, evidence fragments, claims, and annotations are shared storage primitives | No cross-mode object links or mode-specific workflows |
| Geospatial metadata | Partial | Country/region/geographic-scope fields; public-data services normalize coordinates for GDACS, USGS, FIRMS, and weather; conservative extraction, normalization, distance, radius, and geofence helpers exist; coverage counts exist | Coordinates are not persisted as item fields and there is no common location entity |
| Geospatial research | Partial | `/api/geospatial/extract`, `/normalize`, and `/distance` provide bounded helper operations and validate WGS84 bounds; geofence helpers are tested in the service layer | There is no geocoding, reverse geocoding, affected-area workflow, location timeline, source-linked marker, or map view |
| Route/area awareness | Planned | No route or area-awareness endpoint | No route calculation, road/closure layer, route observations, alternatives, offline route packs, or route-change alerts |

## Important implementation boundary

The public-data module contains coordinate-aware normalizers, and the
geospatial helper/API layer provides explicit coordinate extraction,
normalization, and distance calculations. These are still bounded primitives:
public-data observations return in-memory `PublicObservation` objects, are not
wired into workspace ingestion, and coordinates are not persisted into
`items`. There is no map or route workflow.

Likewise, `build_knowledge_graph()` and alias normalization are tested service
helpers, while the current analysis rebuild route still uses the older
`extract_entities()`/`relationships_for_item()` path. The ledger therefore does
not describe alias-aware graph normalization as end-to-end complete.

## Verification run

Command:

```text
python -m pytest -q tests/test_app.py tests/test_claims.py tests/test_clustering.py tests/test_entities.py tests/test_incident_suggestions.py tests/test_knowledge_graph.py tests/test_public_data.py
```

Result: **91 passed, 0 failed** after the workflow/geospatial batch.

The batch also fixed the two previously known defects: research catalog
metadata now includes free research/dataset sources, direct route reuse
normalizes FastAPI defaults, and static routes are registered before generic
workflow routes.

## Additional workflow/geospatial smoke check

The audit also exercised the current API in an isolated temporary database.
Workflow creation/listing works for all five workflow types, and geospatial
extraction, normalization, validation, and distance routes are covered by
dedicated regression tests.
