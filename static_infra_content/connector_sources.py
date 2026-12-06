"""Declared data sources: typed data the SDK reads with `load_declaration`.

Three bundled catalogs map onto the medulla geospatial-v1 vocabulary: every
datacenter record becomes one :Datacenter, every dam one :Dam, every
submarine cable one :SubmarineCable (MEDULLA-GEOSPATIAL-R001), through each
stream's `ontology_class` hint — never by re-declaring the class here. The
resolver boundary is `scion_sdk.geospatial.resolve_ontology_class` (SCION-
SOURCE-INGEST-R018): it resolves the twenty geospatial-v1 classes and
refuses every other hint, and these three classes are among them, so the
mapping is declared, not hoped for. Identity rides the source's own mark
(`registeredMark` from the record id), positions are the catalogs'
representative points, and each catalog's license terms ride the evidence
spine per the mapping contract's rule 5 — the credit line ships inside every
catalog document, and `static_infra_content/data/NOTICE.md` holds the terms.
Bounded sweeps and durable receipts are the SDK source lifecycle
(SCION-SOURCE-INGEST-R001); the retention window is a governed engine fact.
See CONN-STATIC-INFRA-CONTENT-R002 and the binding contracts: medulla
specs/geospatial-world-model/contracts/connector-geospatial-mapping.md and
scion-sdk specs/scion-source-ingest/contracts/geospatial-live-feed.md.
"""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="static_infra_content_get_datacenters",
        source_id="static_infra_datacenters",
        record_type="Datacenter",
        records_path="records",
        id_field="id",
        title_field="name",
        ontology_class="Datacenter",
        fields={"geoLatitude": "lat", "geoLongitude": "lon", "registeredMark": "id"},
    ),
    source_meta(
        tool="static_infra_content_get_dams",
        source_id="static_infra_dams",
        record_type="Dam",
        records_path="records",
        id_field="id",
        title_field="name",
        ontology_class="Dam",
        fields={"geoLatitude": "lat", "geoLongitude": "lon", "registeredMark": "id"},
    ),
    source_meta(
        tool="static_infra_content_get_submarine_cables",
        source_id="static_infra_submarine_cables",
        record_type="SubmarineCable",
        records_path="records",
        id_field="id",
        title_field="name",
        ontology_class="SubmarineCable",
        fields={"geoLatitude": "lat", "geoLongitude": "lon", "registeredMark": "id"},
    ),
)
