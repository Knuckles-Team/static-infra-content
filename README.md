# static-infra-content

![PyPI - Version](https://img.shields.io/pypi/v/static-infra-content)
![PyPI - License](https://img.shields.io/pypi/l/static-infra-content)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/static-infra-content)

> MCP connector for bundled static-infrastructure catalogs.

**Narrated overview:** [watch the video (about a minute)](https://github.com/Knuckles-Team/static-infra-content/releases/download/video-0.1.0/final.mp4) ·
[poster frame](https://github.com/Knuckles-Team/static-infra-content/releases/download/video-0.1.0/poster.png)

## Overview

The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the declared ingest sources.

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

## Tools

The SDK serves one tool per `Api` method of `static_infra_content/api_client.py`, named `<prefix>_<method>`. Every tool is read-only.

| Tool | What it does |
|---|---|
| `static_infra_content_get_dams` | Read the bundled dam catalog: every dam the snapshot holds. |
| `static_infra_content_get_datacenters` | Read the bundled datacenter catalog: every datacenter the snapshot holds. |
| `static_infra_content_get_submarine_cables` | Read the bundled submarine-cable catalog: every cable system the snapshot holds. |

## Data sources

Declared in `static_infra_content/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `static_infra_datacenters` | `static_infra_content_get_datacenters` | `Datacenter` |
| `static_infra_dams` | `static_infra_content_get_dams` | `Dam` |
| `static_infra_submarine_cables` | `static_infra_content_get_submarine_cables` | `SubmarineCable` |

## Installation

```bash
pip install static-infra-content
static-infra-content --transport stdio
```

For HTTP, `static-infra-content --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

No settings: the catalogs are bundled with the package and read from disk —
no endpoint to configure, no token, no outbound call.

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/static-infra-content/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written.

## Development

```bash
uv sync --all-extras
uv run pytest
pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.
