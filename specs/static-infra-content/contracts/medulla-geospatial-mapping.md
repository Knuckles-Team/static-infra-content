# Seam: medulla geospatial mapping

Provider: medulla MEDULLA-GEOSPATIAL-R001
Consumer: static-infra-content CONN-STATIC-INFRA-CONTENT-R002

Related rows: `MEDULLA-GEOSPATIAL-R002` (shapes), `CONN-STATIC-INFRA-CONTENT-R003`.

## Wire shape

- The connector declares three sources in `static_infra_content/connector_sources.py`.
- Each source sets `ontology_class` to `Datacenter`, `Dam` or `SubmarineCable`.
- Each source sets `records_path` to `records`, `id_field` to `id` and `title_field` to `name`.
- The fields map `geoLatitude` from `lat`, `geoLongitude` from `lon` and `registeredMark` from `id`.
- The connector never redeclares a domain class.

## Refusal codes

- The connector raises none for this seam.
- The engine refuses a record whose shape violates the geospatial-v1 shapes (MEDULLA-GEOSPATIAL-R002).
