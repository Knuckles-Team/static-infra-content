---
name: static-infra-content-operations
skill_type: skill
domain: connector
description: >-
  Read the bundled static-infrastructure catalogs through the connector's
  MCP tools. Use when answering questions about datacenters, dams or
  submarine cable systems.
---

# Static Infra Content operations

1. Read the datacenter catalog with `static_infra_content_get_datacenters`, the dam catalog with `static_infra_content_get_dams` and the submarine cable catalog with `static_infra_content_get_submarine_cables`. The catalogs are bundled with the package — no settings, no network.
2. Report records with their ids, names and positions, crediting the source per the catalog's credit line: ODbL 1.0 for datacenters and dams (© OpenStreetMap contributors, shared credit; dams also Open Infrastructure Map), CC BY-NC-SA 3.0 non-commercial for submarine cables (© TeleGeography — submarinecablemap.com). See `static_infra_content/data/NOTICE.md`.
3. Never invent a record a catalog does not hold: the catalogs are finite snapshots, and an answer ends where the snapshot ends.
4. These catalogs describe infrastructure organizations, never people: dam operators and cable owners are organizations, never natural persons, and no record names a natural person as its subject.
