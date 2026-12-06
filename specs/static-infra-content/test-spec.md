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

SDK-generated behavior tests (fleet name, content, ontology, source, startup,
version) run from the SDK pytest plugin in any environment that installs it;
this repository copies none of them.
