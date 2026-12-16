# CONN-STATIC-INFRA-CONTENT — Research

Governing spec: [spec.md](spec.md). Plan: [plan.md](plan.md).

## Grounding

- Entry point: `pyproject.toml:25` declares `static-infra-content = "static_infra_content:connector"` under `scion_sdk.connector`.
- Entry point: `pyproject.toml:21` declares the `static-infra-content` console script as `scion_sdk.cli:serve`.
- Caller: `static_infra_content/__init__.py:8` builds the `Connector` from `Api` and `get_client`.
- Caller: `static_infra_content/auth.py:15` `get_client` returns `Api()` with no outbound client.
- Data store: `static_infra_content/api_client.py:21` `DATA_DIR` points at `static_infra_content/data/`.
- Data store: `static_infra_content/api_client.py:30` `_read` loads one bundled JSON catalog.
- Data store: `static_infra_content/data/NOTICE.md:1` holds the license terms.
- Contract: `static_infra_content/connector_contracts.py:30` declares the `CATALOG_UNREADABLE` refusal for each tool.
- Contract: `static_infra_content/connector_sources.py:27` declares the three `source_meta` sources.
- SDK error path: `Api` methods run in `scion_sdk/mcp/_method_invoke.py:136` with no exception handling. The middleware at `scion_sdk/mcp/middleware.py:125` keeps three kinds of error as they are (`scion_sdk/mcp/middleware.py:59`). They are an error with an integer `code` and string `reason`, a `PermissionError` and a `ToolError`. A plain `ValueError` or `TypeError` reaches the FastMCP handler (`fastmcp/server/middleware/error_handling.py:105`). The caller then sees JSON-RPC error -32602 `Invalid params` with the exception text. No code under `scion_sdk/mcp/` reads `ToolStep.refusals`. The `Refusal` entries only feed the contracts graph (`scion_sdk/surface_contracts/__init__.py:335`).
- A `FileNotFoundError` from a missing catalog file is served as -32001 `Not found` (`fastmcp/server/middleware/error_handling.py:107`).
- Existing row: `CONN-STATIC-INFRA-CONTENT-R001` to `CONN-STATIC-INFRA-CONTENT-R004` in [requirements.md](requirements.md).
- Cross-repo row: `MEDULLA-GEOSPATIAL-R001` (vocabulary), `MEDULLA-GEOSPATIAL-R002` (shapes).
- Cross-repo row: `SCION-SOURCE-INGEST-R018` (resolver boundary) and `SCION-SOURCE-INGEST-R001` (source lifecycle).
- Test: `tests/test_api_client.py:37` is the first bound test of the connector.

## Assumptions

- A-1: Catalog tools take no caller parameter. Status: resolved-by-fact `static_infra_content/api_client.py:45`. Decision: no input guard is needed.
- A-2: A malformed document refuses. Status: resolved-by-fact `tests/test_api_client.py:82`. Decision: the test covers invalid JSON.
- A-3: Retention is engine-side. Status: decided D-1. Decision: the connector holds no retention code.
- A-4: The three class hints name geospatial-v1 classes. Status: resolved-by-fact `static_infra_content/connector_sources.py:34` and the cross-repo row `MEDULLA-GEOSPATIAL-R001`. Decision: the hints stay as declared.
- A-5: Snapshots update only on re-bundling. Status: decided D-2. Decision: no refresh tool exists.

## Gap sweep

- crud: CONN-STATIC-INFRA-CONTENT-R001
- consumers: CONN-STATIC-INFRA-CONTENT-R002
- config: n/a: the connector declares no settings variable
- docs: CONN-STATIC-INFRA-CONTENT-R003
- observability: n/a: the SDK serving layer owns trace events and metrics
- security-privacy: CONN-STATIC-INFRA-CONTENT-R004
- performance: n/a: each call reads one local file
- deploy: n/a: the package ships as a library with bundled data and no deploy step
- non-goals: CONN-STATIC-INFRA-CONTENT-R004

## Contradictions

- same-repo: none found against the rows of this repository
- cross-repo-index: none found with `pipelines-hook spec-id-index`; the index is absent locally, so the sweep covers the cited rows only
- constitution: none found
- ecosystem-boundaries: none found; the vocabulary stays in medulla and the runtime stays in scion-sdk
- C-1: The tool contract names `CATALOG_UNREADABLE`, but the code raises `ValueError` for invalid JSON, `TypeError` for a wrong shape and `FileNotFoundError` for a missing file. The SDK does not map the contract code. Resolution: decided D-3.

## Decisions

- D-1: The connector holds no retention code.
- D-2: No refresh tool exists; snapshots change only on re-bundling.
- D-3: The contract code `CATALOG_UNREADABLE` documents the refusal. The wire carries -32602 `Invalid params` for `ValueError` and `TypeError`, and -32001 `Not found` for a missing file. Mapping codes onto errors belongs to scion-sdk.
- D-4: The missing-file and wrong-shape refusals stay in `CONN-STATIC-INFRA-CONTENT-R001` without a bound test. The failure-mode cell says so.
- D-5: The cross-repo rows stay cited as written. The `contract-coverage` gate and the cross-repo index check them once the index is available.

## Alternatives

- Fetch the catalogs from their sources at call time. Rejected: the connector makes no network call and the snapshots are finite.
- One dispatch tool with a catalog parameter. Rejected: three operations stay three tools, and a parameter would create a path input.
- Redeclare the three domain classes in the connector ontology. Rejected: medulla owns the geospatial-v1 vocabulary.

## Review

- Author: connector author agent
- Reviewer: independent reviewer agent
- R-1: C-1 claimed the SDK maps the raised errors onto `CATALOG_UNREADABLE`. It does not; the caller sees -32602 or -32001. Closed by: decided D-3
- R-2: Grounding cited `pyproject.toml`, `__init__.py`, `connector_contracts.py` and A-1 at wrong lines; all are corrected. Closed by: CONN-STATIC-INFRA-CONTENT-R001
- R-3: The rows, `spec.md`, `plan.md` and the contract named `scion_sdk.geospatial.resolve_ontology_class`; the installed scion-sdk has no such module. The text now cites the live-feed convention only. Closed by: CONN-STATIC-INFRA-CONTENT-R002
- R-4: No bound test covers the missing-file or wrong-shape refusal; only invalid JSON is tested (`tests/test_api_client.py:82`). Closed by: decided D-4
- R-5: `spec.md` and `plan.md` described the catalog compilation and a skipped dam shape; no code or test in this repository backs it. The edge case is removed. Closed by: CONN-STATIC-INFRA-CONTENT-R001
- R-6: `plan.md` named an internal source project and its files; those names are removed. Closed by: CONN-STATIC-INFRA-CONTENT-R002
R-7: The cited cross-repo rows `MEDULLA-GEOSPATIAL-*` and `SCION-SOURCE-INGEST-*` are absent from the local medulla and scion-sdk spec trees, and the installed scion-sdk has no `geospatial` module. Closed by: decided D-5
- The hosting rule and the digest reference implementation are owned in pipelines (PIPE-PAGES-R071): CONN-STATIC-INFRA-CONTENT-R006 and CONN-STATIC-INFRA-CONTENT-R007 consume them by reference; this connector commits the scene sources, the digest record and the README embed.
