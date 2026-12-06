# CONN-STATIC-INFRA-CONTENT — Static Infra Content connector

Owner: static-infra-content.

## Outcome

The static-infra connector serves the bundled static-infrastructure catalogs
over MCP: one read tool per catalog (datacenters, dams and submarine
cables), each read from the package's own data directory with no caller-
reachable path. The three catalogs map onto the medulla geospatial-v1
classes `:Datacenter`, `:Dam` and `:SubmarineCable` through declared source
mappings — positions are the snapshots' representative points, identities
ride the sources' own marks, and each catalog's license terms ride the
evidence spine with its credit line. No network, no writes, and no person
as a subject anywhere in the catalogs: dam operators and cable owners are
organizations, never natural persons.

## Caller chain

A caller reads a catalog through the served tools
`static_infra_content_get_datacenters`, `static_infra_content_get_dams` and
`static_infra_content_get_submarine_cables`
(`static_infra_content/api_client.py`); the SDK serves one tool per `Api`
method. The declared sources (`static_infra_content/connector_sources.py`)
are the ingestion path: bounded sweeps and durable receipts ride the SDK
source lifecycle (SCION-SOURCE-INGEST-R001), with no connector-side change
to the reads.

## Cross-repo seams

- Binds the medulla contract `specs/geospatial-world-model/contracts/connector-geospatial-mapping.md` (MEDULLA-GEOSPATIAL-R001 vocabulary, MEDULLA-GEOSPATIAL-R002 shapes): the three streams map onto classes the vocabulary declares, positions are fixes, license terms ride the evidence spine, and the connector never re-declares a domain class.
- Binds the scion-sdk contract `specs/scion-source-ingest/contracts/geospatial-live-feed.md` (SCION-SOURCE-INGEST-R018/R018.1): the resolver boundary `resolve_ontology_class` (the twenty classes, every other hint refused) is why the mappings are declared through `ontology_class` hints; the ethics line (no person class, no natural-person subject) is stated in the prompts, the skill and this spec.

## Scope

In scope: the catalog reads, the bundled data and its compilation, the
declared source mappings, the prompts, skills and ontology bookkeeping of
the static-infra surface.
Out of scope: server start, tests of SDK behavior, version files, container
rendering and gates (the SDK and pipelines own them); the geospatial
vocabulary itself (medulla); retention enforcement (the engine); person
data (out of scope by the catalogs' own terms); any update cadence — the
snapshots are finite and re-bundled deliberately.

## Why a new spec

No spec in this repository owns the static-infra operations, and no
connector spec owns the bundled-catalog surface. The geospatial vocabulary
these catalogs map onto is owned by medulla (MEDULLA-GEOSPATIAL); the
adapter family convention is owned by scion-sdk (SCION-SOURCE-INGEST-R018).
This spec owns this connector's behavior against those contracts, including
the bundled data's license terms and compilation.
