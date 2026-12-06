"""The bundled static-infrastructure catalog operations. The SDK serves one MCP tool per public method.

Three catalogs ship with the package — datacenters, dams and submarine
cables — compiled from their source snapshots with their credit lines
(``static_infra_content/data/NOTICE.md``). Each tool reads exactly one
bundled catalog and returns its records as the snapshot holds them: no
network, no writes, and no caller-supplied path — the catalog a method reads
is fixed by the method itself, so no caller input reaches the filesystem.
The records carry the geospatial-v1 positions (representative points) and
identities (the source's own marks) the source declarations map
(:Datacenter, :Dam, :SubmarineCable).
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

#: The bundled catalogs, as the package ships them.
DATA_DIR = Path(__file__).resolve().parent / "data"


class Api:
    """One method per bundled catalog."""

    def __init__(self, data_dir: Path | None = None) -> None:
        self._data_dir = Path(data_dir) if data_dir is not None else DATA_DIR

    def _read(self, file_name: str, catalog: str) -> dict[str, Any]:
        """One bundled catalog, read as the snapshot holds it."""
        document = json.loads((self._data_dir / file_name).read_text(encoding="utf-8"))
        if (
            not isinstance(document, dict)
            or not isinstance(document.get("records"), list)
        ):
            raise ValueError(f"the bundled {catalog} catalog is malformed")
        records = document["records"]
        return {
            "catalog": catalog,
            "credit": document.get("credit"),
            "count": len(records),
            "records": records,
        }

    def get_datacenters(self) -> dict[str, Any]:
        """Read the bundled datacenter catalog: every datacenter the snapshot holds.

        The records carry their ids, names (null where the source names
        none), representative positions and the source credit line. The
        catalog is a finite bundled snapshot: the answer ends where the
        snapshot ends. Read-only — there is no write path.
        """
        return self._read("datacenters.json", "datacenters")

    def get_dams(self) -> dict[str, Any]:
        """Read the bundled dam catalog: every dam the snapshot holds.

        The records carry their ids, names (null where the source names
        none), representative positions and the source credit line. The
        catalog is a finite bundled snapshot: the answer ends where the
        snapshot ends. Read-only — there is no write path.
        """
        return self._read("dams.json", "dams")

    def get_submarine_cables(self) -> dict[str, Any]:
        """Read the bundled submarine-cable catalog: every cable system the snapshot holds.

        One record per cable system, however many segments the source draws
        it as, standing at the drawn line nearest TeleGeography's label
        point. The records carry their ids, names, positions and the source
        credit line — CC BY-NC-SA 3.0, non-commercial. The catalog is a
        finite bundled snapshot: the answer ends where the snapshot ends.
        Read-only — there is no write path.
        """
        return self._read("submarine-cables.json", "submarine-cables")
