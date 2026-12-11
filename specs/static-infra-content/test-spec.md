# CONN-STATIC-INFRA-CONTENT — Test specification

| Test ID | Requirement | Proving test |
|---|---|---|
| T-001 | `CONN-STATIC-INFRA-CONTENT-R001` | `tests/test_api_client.py::test_each_catalog_tool_reads_its_bundled_document` |
| T-002 | `CONN-STATIC-INFRA-CONTENT-R001` | `tests/test_api_client.py::test_every_catalog_record_carries_an_identity_and_a_position` |
| T-003 | `CONN-STATIC-INFRA-CONTENT-R001` | `tests/test_api_client.py::test_no_caller_parameter_reaches_the_filesystem` |
| T-004 | `CONN-STATIC-INFRA-CONTENT-R001` | `tests/test_api_client.py::test_the_catalog_directory_is_the_package_data_directory` |
| T-005 | `CONN-STATIC-INFRA-CONTENT-R001` | `tests/test_api_client.py::test_a_malformed_catalog_refuses` |
| T-006 | `CONN-STATIC-INFRA-CONTENT-R002` | `tests/test_api_client.py::test_the_three_declared_streams_map_onto_the_geospatial_classes` |
| T-007 | `CONN-STATIC-INFRA-CONTENT-R002` | `tests/test_api_client.py::test_the_source_module_cites_the_resolver_boundary` |
| T-008 | `CONN-STATIC-INFRA-CONTENT-R002` | `tests/test_api_client.py::test_every_catalog_carries_its_credit_line` |
| T-009 | `CONN-STATIC-INFRA-CONTENT-R003` | `tests/test_api_client.py::test_the_ontology_declares_only_sync_bookkeeping` |
| T-010 | `CONN-STATIC-INFRA-CONTENT-R004` | `tests/test_api_client.py::test_the_connector_never_tracks_a_person` |

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-STATIC-INFRA-CONTENT-R001` | `CONN-STATIC-INFRA-CONTENT-R001` (the tools take no parameter; a malformed document refuses) | n/a: a missing file raises `FileNotFoundError` and has no bound test | n/a: each call is a read of immutable bundled files | `CONN-STATIC-INFRA-CONTENT-R001` (a malformed document returns no partial result) | n/a: reads are idempotent | n/a: one local file read, no outbound call | `CONN-STATIC-INFRA-CONTENT-R001` (no caller path reaches the filesystem) | n/a: the snapshots are re-bundled with a package release |
| `CONN-STATIC-INFRA-CONTENT-R002` | n/a: declarations are static data | n/a: the SDK source loader owns hint resolution | n/a: declarations are immutable | n/a: the SDK source lifecycle owns sweep receipts | n/a: the SDK source lifecycle owns retries | n/a: the SDK source lifecycle owns sweep bounds | n/a: no credential exists | n/a: classes come from geospatial-v1; the connector holds no migration |
| `CONN-STATIC-INFRA-CONTENT-R003` | n/a: the ontology takes no input | n/a: the file ships in the package | n/a: the ontology is static | n/a: one file loads whole | n/a: loading is idempotent | n/a: no I/O beyond one file | n/a: the ontology holds no policy | n/a: bookkeeping classes only, nothing to migrate |
| `CONN-STATIC-INFRA-CONTENT-R004` | `CONN-STATIC-INFRA-CONTENT-R004` (a person field is out of scope) | n/a: no dependency | n/a: static declarations | n/a: no multi-step operation | n/a: no operation to retry | n/a: no I/O | `CONN-STATIC-INFRA-CONTENT-R004` (organizations only) | n/a: the boundary applies to every release |

SDK-generated behavior tests (fleet name, content, ontology, source, startup,
version) run from the SDK pytest plugin in any environment that installs it;
this repository copies none of them.
| `CONN-STATIC-INFRA-CONTENT-R005` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-STATIC-INFRA-CONTENT-R005` (the bound test fails when a pin leaves the 0.16 line or the lock resolves another line) |

## Row test entries

- `CONN-STATIC-INFRA-CONTENT-R005`: `tests/test_scion_0_16.py::test_the_scion_sdk_0_16_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.16.0,<0.17, reads uv.lock for a resolved 0.16.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
