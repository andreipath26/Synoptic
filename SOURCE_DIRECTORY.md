# Synoptic source directory layer

Synoptic is not limited to the curated seed catalog. The source directory layer searches public registries at request time and returns inspectable candidates that the user can add to a workspace.

## Directories

- Open Data Inception: a global directory of more than 2,600 open-data portals.
- Datashades CKAN registry: a public directory of CKAN portals.
- Humanitarian Data Exchange: humanitarian, health, disaster, geospatial, and economic datasets.
- Data.gov CKAN catalog: government, economic, environment, health, science, and geospatial datasets.
- Zenodo: research outputs, datasets, and software records.
- OpenAlex: scholarly works, institutions, authors, and topics.
- Crossref: public DOI and publication metadata.
- Hugging Face datasets: public research and machine-learning datasets.

## API

- `GET /api/source-directory`
- `q` searches a registry.
- `family` filters by source family.
- `registry` limits the search to one or more registries.
- `limit` controls the returned page.

The response preserves the source URL, directory provenance, family, data role, access mode, country metadata, and description. A directory result is only metadata until the user explicitly adds it to a workspace.

## Free-first behavior

The directory layer does not require a paid data subscription. Some registries may impose fair-use limits or optional keys at higher volume; those are not required for normal browsing. Paid providers remain optional extensions and are not part of the baseline.

## Scope

Directory records are not automatically ingested. Synoptic avoids downloading thousands of datasets blindly. It lets the user search, inspect, select, and then add the sources that match the workspace scope.

---

## Roadmap authority

This document is a supporting specification, research, design, policy, or status reference for Synoptic. The authoritative implementation order, dependencies, phase status, completion gates, and next work are maintained in [ROADMAP.md](ROADMAP.md). If this document conflicts with ROADMAP.md on implementation order or status, ROADMAP.md wins. This file remains authoritative only for detailed requirements within its narrowly defined subject.
