# CONN-STATIC-INFRA-CONTENT — Plan

## Architecture

`static_infra_content/data/` holds the three bundled catalogs — JSON
documents carrying their credit line and their records (id, name,
representative position) — compiled from public source snapshots and
governed by `static_infra_content/data/NOTICE.md`. `static_infra_content/api_client.py`
holds one method per catalog read: each method reads exactly one bundled
document from the package's data directory and returns it as the snapshot
holds it. `static_infra_content/auth.py` declares the client — there is no
outbound call, so no auth scheme, TLS profile or settings variable. The SDK
`Connector` and `run` entry serve one tool per method, the prompts, skills,
ontology resources and the three declared source mappings.

## Interfaces

Entry point `scion_sdk.connector`: `static-infra-content = "static_infra_content:connector"`.
Settings: none — the catalogs are bundled, no endpoint is configured and no
token exists. Tools: `static_infra_content_get_datacenters`,
`static_infra_content_get_dams`, `static_infra_content_get_submarine_cables`.
Sources: three (`static_infra_content/connector_sources.py::SOURCES`), each
mapping onto a geospatial-v1 class through its `ontology_class` hint.

## Reuse

The compilation places datacenters and dams at the average vertex of their outline. It collapses each submarine cable system to one record at the drawn-line vertex nearest the label point. The geospatial vocabulary: medulla geospatial-v1 (MEDULLA-GEOSPATIAL-R001). The live-feed convention: SCION-SOURCE-INGEST-R018. The source lifecycle the streams ride: SCION-SOURCE-INGEST-R001. Auth, TLS, delegation and retries: none declared —
the SDK components exist but this connector makes no outbound call.

## Decisions

- The plan quoted content-only; this landing keeps the full profile with a vendored data declaration because the content-only profile registers no tool and declares no stream, leaving the bundled facts no ingestion path. The vendored declaration keeps the byte-identical bundled semantics.
- Bundled, not fetched: the catalogs are finite snapshots shipped with the package, so the tools read from disk and make no network call. A caller-supplied path is impossible by construction — each method reads exactly the file it is bound to.
- One tool per catalog, parameter-free: the three catalogs are three operations of the surface, not one dispatch tool; with no parameter there is no input to guard, and the guard is structural (the package data directory is the only read location).
- The compilation keeps the source's own semantics: datacenters and dams stand at the average vertex of their outline; submarine cables collapse multi-segment systems to one record per system at the drawn-line vertex nearest TeleGeography's label point.
- Identities ride the sources' own marks: OSM ids for datacenters and dams, TeleGeography system slugs for cables — unique within each catalog, verified by the bound tests.
- Credits and terms ship with the data: every catalog document carries its credit line, and `NOTICE.md` holds the license terms (ODbL 1.0 for the OSM extracts; CC BY-NC-SA 3.0, non-commercial, for the cables — commercial deployments must remove that catalog or license it from TeleGeography).
- Bookkeeping-only ontology: the connector declares `StaticInfraSyncRun`, never a domain class (the medulla mapping contract); the three domain classes roll up from geospatial-v1 through the source declarations.
- No retention code: the window fact is governed engine-side.
- No outbound calls need no token: the client declaration states it; no secret in source or config.

## Summary

The connector serves three read-only tools over bundled static-infrastructure catalogs. Each tool reads one packaged JSON document. Three declared sources map the records onto geospatial-v1 classes. The runtime owner is `scion-sdk`, whose `Connector` entry this package reuses.

## Technical Context

- **Language/Version**: Python 3.12–3.14
- **Primary Dependencies**: `scion-sdk`
- **Storage**: bundled JSON files in `static_infra_content/data/`; the connector writes nothing
- **Testing**: pytest, offline, with the SDK pytest plugin
- **Target Platform**: Linux containers (fleet pipeline images)
- **Project Type**: connector (MCP server)
- **Performance Goals**: each read loads one local file; no network call
- **Constraints**: no caller input reaches the filesystem; no outbound call
- **Scale/Scope**: three tools, three sources

## Constitution Check

- One owner per concept: pass. This connector owns the catalog reads and mappings; medulla owns the vocabulary and scion-sdk owns the runtime.
- Connectors depend on the SDK only: pass.
- No ratchets: pass. The rows add no suppression.

## Project Structure

```text
static_infra_content/__init__.py            existing  Connector declaration
static_infra_content/api_client.py          existing  Api with one method per catalog
static_infra_content/auth.py                existing  client declaration, no outbound call
static_infra_content/connector_sources.py   existing  three declared sources
static_infra_content/connector_contracts.py existing  tool-use contract and refusals
static_infra_content/data/                  existing  bundled catalogs and NOTICE.md
static_infra_content/ontology/              existing  bookkeeping ontology
static_infra_content/prompts/               existing  packaged prompts
static_infra_content/skills/                existing  packaged skills
tests/test_api_client.py                    existing  offline suite
```

## Phase 0: Research

No unknowns. `research.md` grounds every touched entry point, store and cross-repo row.

## Phase 1: Design

- **Owner:** static-infra-content owns every row; `scion-sdk` owns the runtime and ingest lifecycle; medulla owns the vocabulary.
- **Cohesion:** one `Api` method per catalog over one private `_read` helper.
- **Dependency direction:** the package depends on `scion-sdk` only.
- **Interface depth:** None. The served surface reuses the SDK `Connector` registration.
- **Special cases:** invalid JSON or a missing `records` list refuses.
- **State:** none. Each call reads the file again.
- **Environment:** Python 3.12–3.14; no network.

## Phase 2: Task approach

`tasks.md` holds one task line per requirement row: the reads first, then the source mappings, then the ontology and ethics rows.

## Complexity Tracking

None. The constitution check passed and no row adds an exception.

## Build contract

The repository pre-commit hooks apply. The offline suite (`pytest -q`) has no network dependency, and each row has a bound test that exists and runs.

## Production caller chain

1. A fleet agent reaches the `static-infra-content` server through arbora over MCP.
2. The `Connector` in `static_infra_content/__init__.py` serves one tool per `Api` method.
3. The tool calls `Api._read` in `static_infra_content/api_client.py`, which loads one file from `static_infra_content/data/`.
4. The SDK source lifecycle loads `static_infra_content/connector_sources.py::SOURCES` for ingestion.

## Cross-repo seams

- [Medulla geospatial mapping](contracts/medulla-geospatial-mapping.md) (MEDULLA-GEOSPATIAL-R001, MEDULLA-GEOSPATIAL-R002): the streams map onto declared classes.
- [Scion-sdk geospatial live-feed](contracts/scion-geospatial-live-feed.md) (SCION-SOURCE-INGEST-R018): the live-feed convention for the `ontology_class` hint.
