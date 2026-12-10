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

- Binds the medulla contract `specs/geospatial-world-model/contracts/connector-geospatial-mapping.md` (MEDULLA-GEOSPATIAL-R001 vocabulary, MEDULLA-GEOSPATIAL-R002 shapes): the three streams map onto classes the vocabulary declares, positions are representative points, license terms ride the evidence spine, and the connector never redeclares a domain class.
- Binds the scion-sdk contract `specs/scion-source-ingest/contracts/geospatial-live-feed.md` (SCION-SOURCE-INGEST-R018/R018.1): the live-feed convention admits the classes the vocabulary declares, which is why the mappings are declared through `ontology_class` hints; the ethics line (no person class, no natural-person subject) is stated in the prompts, the skill and this spec.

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

## User Scenarios & Testing

### User Story 1 - Read a catalog (Priority: P1)

An operator reads one bundled catalog of datacenters, dams or submarine cables. The reply carries the credit line, the count and the records.

**Acceptance Scenarios**:

1. **Given** the packaged data, **When** a catalog tool runs, **Then** the reply holds the catalog name, credit line, count and records.
2. **Given** any catalog tool, **When** it runs, **Then** it takes no caller parameter and reads only its own bundled file.

### User Story 2 - Ingest the catalogs (Priority: P1)

The SDK source lifecycle loads three declared sources. Each maps its records onto a geospatial-v1 class with license terms on the evidence spine.

**Acceptance Scenarios**:

1. **Given** the declared sources, **When** the SDK resolves their hints, **Then** the streams map onto `:Datacenter`, `:Dam` and `:SubmarineCable`.
2. **Given** a catalog document, **When** it is read, **Then** it carries its credit line.

### User Story 3 - Organizations only (Priority: P2)

A steward checks that no stream or field names a natural person.

**Acceptance Scenarios**:

1. **Given** the declared sources and ontology, **When** the steward inspects them, **Then** no person class or person field exists.

### Edge Cases

- A catalog file with invalid JSON refuses; the tool never returns a partial document.
- A catalog document without a `records` list refuses as malformed.
- A record without a source name carries a null name.

## Requirements

- **FR-001**: One tool per bundled catalog, with no caller-reachable path. Rows: `CONN-STATIC-INFRA-CONTENT-R001`.
- **FR-002**: Three declared sources map onto the geospatial-v1 classes. Rows: `CONN-STATIC-INFRA-CONTENT-R002`.
- **FR-003**: The ontology declares lifecycle bookkeeping only. Rows: `CONN-STATIC-INFRA-CONTENT-R003`.
- **FR-004**: No stream or field names a natural person. Rows: `CONN-STATIC-INFRA-CONTENT-R004`.

## Success Criteria

- **SC-001**: Each of the three catalog tools returns its bundled records with a credit line and no network call. Rows: `CONN-STATIC-INFRA-CONTENT-R001`.
- **SC-002**: All three declared streams resolve onto their geospatial-v1 class. Rows: `CONN-STATIC-INFRA-CONTENT-R002`.

## Assumptions

- The catalogs are finite snapshots; the maintainers re-bundle them deliberately.
- The SDK resolver boundary accepts the three class hints.
- The retention window is a governed engine fact, not connector code.
