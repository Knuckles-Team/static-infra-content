# Bundled third-party data

The catalogs in this directory are bundled third-party snapshots. They are
NOT covered by this repository's MIT license: each keeps its own terms, and
this repository claims no rights in them beyond redistribution under those
terms. The credit line of each catalog ships inside the catalog document.

## Datacenters — `datacenters.json`

© OpenStreetMap contributors (shared credit). Licensed **ODbL 1.0**
(OpenStreetMap extract). Commercial use: permitted with attribution and
share-alike on the data. Source snapshot: gods-eye-view
`src/data/local_data/datacenters/`.

## Dams — `dams.json`

© OpenStreetMap contributors (shared credit) + Open Infrastructure Map.
Licensed **ODbL 1.0** (OpenInfraMap / OSM extract + OSM API). Commercial
use: permitted with attribution and share-alike on the data. Source
snapshot: gods-eye-view `src/data/local_data/dams/`.

## Submarine cables — `submarine-cables.json`

© TeleGeography — submarinecablemap.com. Licensed **CC BY-NC-SA 3.0**:
attribution required, **NON-COMMERCIAL only**, and redistributed or adapted
copies stay under the same license. Commercial users must remove this
catalog or obtain a commercial license from TeleGeography. Source snapshot:
gods-eye-view `src/data/local_data/telegeography_submarine_cables/cable-geo.json`.

## The compilation

The bundled records are a compilation: per record an id, a name (null when
the source names none) and a representative position — datacenters and dams
at the average vertex of their outline, submarine cables at the drawn-line
vertex nearest TeleGeography's label point, with multi-segment cable systems
collapsed to one record per system. The compilation keeps the source terms
above; the underlying data remains its owners'.
