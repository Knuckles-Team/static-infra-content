# CONN-STATIC-INFRA-CONTENT — Plan

## Architecture

`static_infra_content/data/` holds the three bundled catalogs — JSON
documents carrying their credit line and their records (id, name,
representative position) — compiled from the gods-eye-view snapshots and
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

The compilation mirrors the gods-eye-view readers it bundles for:
`infrastructureData.js` (featurePoint — the average vertex of a feature's
outline; name resolution; the osm_id identity) and the submarine-cable layer
(one record per cable system however many features it is drawn as, standing
at the drawn-line vertex nearest TeleGeography's label point). The
geospatial vocabulary and its resolver boundary: medulla geospatial-v1
(MEDULLA-GEOSPATIAL-R001) and `scion_sdk.geospatial.resolve_ontology_class`
(SCION-SOURCE-INGEST-R018). The source lifecycle the streams ride:
SCION-SOURCE-INGEST-R001. Auth, TLS, delegation and retries: none declared —
the SDK components exist but this connector makes no outbound call.

## Decisions

- The plan quoted content-only; this landing keeps the full profile with a vendored data declaration because the content-only profile registers no tool and declares no stream, leaving the bundled facts no ingestion path. The vendored declaration keeps the byte-identical bundled semantics.
- Bundled, not fetched: the catalogs are finite snapshots shipped with the package, so the tools read from disk and make no network call. A caller-supplied path is impossible by construction — each method reads exactly the file it is bound to.
- One tool per catalog, parameter-free: the three catalogs are three operations of the surface, not one dispatch tool; with no parameter there is no input to guard, and the guard is structural (the package data directory is the only read location).
- The compilation keeps the source's own semantics: datacenters and dams stand at the average vertex of their outline (the source reader's featurePoint; one dam source feature drawn as a MultiLineString carries no point and is skipped, as the source reader skips it); submarine cables collapse multi-segment systems to one record per system at the drawn-line vertex nearest TeleGeography's label point, as the source's own analyst records do.
- Identities ride the sources' own marks: OSM ids for datacenters and dams, TeleGeography system slugs for cables — unique within each catalog, verified by the bound tests.
- Credits and terms ship with the data: every catalog document carries its credit line, and `NOTICE.md` holds the license terms (ODbL 1.0 for the OSM extracts; CC BY-NC-SA 3.0, non-commercial, for the cables — commercial deployments must remove that catalog or license it from TeleGeography).
- Bookkeeping-only ontology: the connector declares `StaticInfraSyncRun`, never a domain class (the medulla mapping contract); the three domain classes roll up from geospatial-v1 through the source declarations.
- No retention code: the window fact is governed engine-side.
- No outbound calls need no token: the client declaration states it; no secret in source or config.
