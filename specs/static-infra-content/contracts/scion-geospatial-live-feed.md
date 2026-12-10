# Seam: scion-sdk geospatial live-feed convention

Provider: scion-sdk SCION-SOURCE-INGEST-R018
Consumer: static-infra-content CONN-STATIC-INFRA-CONTENT-R002

Related row: `SCION-SOURCE-INGEST-R001` (source lifecycle).

## Wire shape

- Each source passes an `ontology_class` hint to `source_meta`.
- The hints name `Datacenter`, `Dam` and `SubmarineCable`, classes the vocabulary declares.
- The SDK source lifecycle owns bounded sweeps, durable receipts and checkpoint advance.

## Refusal codes

- The live-feed convention governs hints outside the vocabulary.
- The connector declares no refusal of its own for this seam.
