# static-infra-content

MCP connector for bundled static-infrastructure catalogs. The SDK serves
everything over MCP: tools, prompts, skills, ontology resources and the
declared ingest sources.

    pip install static-infra-content
    static-infra-content --transport stdio

No settings: the catalogs are bundled with the package and read from disk —
no endpoint to configure, no token, no outbound call.

| Catalog | Records | Class | Source and terms |
|---|---|---|---|
| `data/datacenters.json` | 4,352 | `:Datacenter` | © OpenStreetMap contributors (shared credit) — ODbL 1.0 |
| `data/dams.json` | 705 | `:Dam` | © OpenStreetMap contributors + Open Infrastructure Map — ODbL 1.0 |
| `data/submarine-cables.json` | 694 | `:SubmarineCable` | © TeleGeography — submarinecablemap.com — CC BY-NC-SA 3.0, **non-commercial** |

Each catalog is a finite snapshot compiled from its source with its credit
line (`static_infra_content/data/NOTICE.md` holds the terms); multi-segment
cable systems are one record each, as the source's own reader keeps them.
The submarine cable catalog is non-commercial: commercial deployments must
remove it or license it from TeleGeography.

The three catalogs map onto the medulla geospatial-v1 classes through the
declared source mappings (`connector_sources.py`): positions are the
snapshots' representative points, identities ride the sources' own marks,
and the connector's own ontology holds only its sync-lifecycle bookkeeping.
The catalogs describe infrastructure organizations, never people — dam
operators and cable owners are organizations, never natural persons. See
`specs/static-infra-content/`.
