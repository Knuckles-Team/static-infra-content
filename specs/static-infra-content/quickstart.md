# CONN-STATIC-INFRA-CONTENT quickstart

Run the served proof from a fresh checkout after `uv sync --locked --extra test`:

- `uv run pytest tests/test_api_client.py::test_each_catalog_tool_reads_its_bundled_document -q`
- `uv run pytest tests/test_api_client.py::test_every_catalog_carries_its_credit_line -q`
- `uv run pytest -q` — the full offline suite; no network dependency

The served scenario reads each of the three bundled catalogs through its tool and checks the record count and credit line. The mapping scenario checks that each declared source resolves onto its geospatial-v1 class.
