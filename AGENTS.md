# Synoptic Agent Instructions

## Required workflow

For every future Synoptic task:

1. Read the repository documentation and current implementation before changing code.
2. Work in large, end-to-end batches rather than small or superficial patches.
3. Use available agents in parallel for clearly disjoint implementation or verification tasks.
4. Integrate agent work into the shared checkout; do not leave useful work isolated or merely reported.
5. Run the complete relevant test suite and production build before reporting completion.
6. Synchronize only verified changes to the repository.
7. Do not claim a feature is complete when it is only a design, stub, mock, or partial implementation.

## Source collection rule

Enabled sources are independent inputs. Synoptic must collect all enabled sources in the same run, preserve each source's provenance and health, and record failures individually. One source must never silently substitute for, suppress, or be presented as another source.

## Product constraints

- Follow the repository documentation as the authority for architecture and scope.
- Keep the free-first baseline fully useful without paid providers or mandatory API keys.
- Preserve original evidence and make derived transformations explicit.
- Keep the deployment lightweight and suitable for a headless server.
- Do not add a provider, country, or editorial viewpoint as an unexplained global truth.

## Roadmap authority

For product scope, implementation order, dependencies, phase status, and completion gates, use [ROADMAP.md](ROADMAP.md). All future Synoptic work must reconcile against that file before implementation and update it when status changes.
