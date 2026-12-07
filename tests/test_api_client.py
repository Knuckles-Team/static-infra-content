"""Tests of the static-infra client logic and its declarations. SDK behavior is tested by the SDK plugin."""

from __future__ import annotations

import importlib
import inspect
import json
from pathlib import Path
from typing import Any

import pytest

from static_infra_content.api_client import DATA_DIR, Api
from static_infra_content.connector_contracts import LOCATIONS
from static_infra_content.connector_sources import SOURCES

PKG = Path(__file__).resolve().parents[1] / "static_infra_content"

CATALOG_FILES = {
    "get_datacenters": "datacenters.json",
    "get_dams": "dams.json",
    "get_submarine_cables": "submarine-cables.json",
}


def _source_entries(sources: tuple[dict[str, Any], ...]) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    for declaration in sources:
        for value in declaration.values():
            if isinstance(value, list):
                entries.extend(entry for entry in value if isinstance(entry, dict))
    return entries


# spec: CONN-STATIC-INFRA-CONTENT-R001
@pytest.mark.spec("CONN-STATIC-INFRA-CONTENT-R001")
def test_each_catalog_tool_reads_its_bundled_document() -> None:
    api = Api()
    for method_name, file_name in CATALOG_FILES.items():
        result = getattr(api, method_name)()
        document = json.loads((DATA_DIR / file_name).read_text(encoding="utf-8"))
        assert result["catalog"] == file_name.removesuffix(".json")
        assert result["credit"] == document["credit"]
        assert result["count"] == len(document["records"])
        assert result["records"] == document["records"]


# spec: CONN-STATIC-INFRA-CONTENT-R001
@pytest.mark.spec("CONN-STATIC-INFRA-CONTENT-R001")
def test_every_catalog_record_carries_an_identity_and_a_position() -> None:
    api = Api()
    for method_name in CATALOG_FILES:
        records = getattr(api, method_name)()["records"]
        assert records, f"{method_name} holds no records"
        ids = [str(record["id"]) for record in records]
        assert len(set(ids)) == len(ids), f"{method_name} record ids are not unique"
        for record in records:
            assert record["name"] is None or isinstance(record["name"], str)
            assert -90.0 <= record["lat"] <= 90.0
            assert -180.0 <= record["lon"] <= 180.0


# spec: CONN-STATIC-INFRA-CONTENT-R001
@pytest.mark.spec("CONN-STATIC-INFRA-CONTENT-R001")
def test_no_caller_parameter_reaches_the_filesystem() -> None:
    api = Api()
    for method_name in CATALOG_FILES:
        signature = inspect.signature(getattr(api, method_name))
        assert not signature.parameters, (
            f"{method_name} takes a caller parameter: {list(signature.parameters)}"
        )


# spec: CONN-STATIC-INFRA-CONTENT-R001
@pytest.mark.spec("CONN-STATIC-INFRA-CONTENT-R001")
def test_the_catalog_directory_is_the_package_data_directory() -> None:
    assert DATA_DIR == PKG / "data"


# spec: CONN-STATIC-INFRA-CONTENT-R001
@pytest.mark.spec("CONN-STATIC-INFRA-CONTENT-R001")
def test_a_malformed_catalog_refuses(tmp_path: Path) -> None:
    malformed = tmp_path / "datacenters.json"
    malformed.write_text("{not json", encoding="utf-8")
    with pytest.raises(ValueError):
        Api(data_dir=tmp_path).get_datacenters()


# spec: CONN-STATIC-INFRA-CONTENT-R002
@pytest.mark.spec("CONN-STATIC-INFRA-CONTENT-R002")
def test_the_three_declared_streams_map_onto_the_geospatial_classes() -> None:
    entries = _source_entries(SOURCES)
    assert len(entries) == 3
    classes = {
        "static_infra_content_get_datacenters": "Datacenter",
        "static_infra_content_get_dams": "Dam",
        "static_infra_content_get_submarine_cables": "SubmarineCable",
    }
    by_tool = {entry["tool"]: entry for entry in entries}
    assert set(by_tool) == set(classes)
    for tool, entry in by_tool.items():
        assert entry["record_type"] == classes[tool]
        assert entry["mapping"]["ontology_class"] == classes[tool]
        assert entry["id_field"] == "id"
        assert entry["title_field"] == "name"
        assert entry["records_path"] == "records"
        assert entry["mapping"]["fields"] == {
            "geoLatitude": "lat",
            "geoLongitude": "lon",
            "registeredMark": "id",
        }


# spec: CONN-STATIC-INFRA-CONTENT-R002
@pytest.mark.spec("CONN-STATIC-INFRA-CONTENT-R002")
def test_the_source_module_cites_the_resolver_boundary() -> None:
    module = importlib.import_module("static_infra_content.connector_sources")
    doc = module.__doc__ or ""
    assert "resolve_ontology_class" in doc
    assert "connector-geospatial-mapping.md" in doc
    assert "geospatial-live-feed.md" in doc


# spec: CONN-STATIC-INFRA-CONTENT-R002
@pytest.mark.spec("CONN-STATIC-INFRA-CONTENT-R002")
def test_every_catalog_carries_its_credit_line() -> None:
    for file_name in CATALOG_FILES.values():
        document = json.loads((DATA_DIR / file_name).read_text(encoding="utf-8"))
        credit = document["credit"]
        assert isinstance(credit, str) and credit.strip()
    cables = json.loads(
        (DATA_DIR / "submarine-cables.json").read_text(encoding="utf-8")
    )
    assert "TeleGeography" in cables["credit"]
    assert "CC BY-NC-SA" in cables["credit"]
    for file_name in ("datacenters.json", "dams.json"):
        document = json.loads((DATA_DIR / file_name).read_text(encoding="utf-8"))
        assert "ODbL" in document["credit"]


# spec: CONN-STATIC-INFRA-CONTENT-R003
@pytest.mark.spec("CONN-STATIC-INFRA-CONTENT-R003")
def test_the_ontology_declares_only_sync_bookkeeping() -> None:
    body = (PKG / "ontology" / "static-infra-content.ttl").read_text(encoding="utf-8")

    assert ":StaticInfraSyncRun a owl:Class" in body
    assert "rdfs:subClassOf core:Event" in body
    for domain_class in (
        ":Datacenter a owl:Class",
        ":Dam a owl:Class",
        ":SubmarineCable a owl:Class",
        ":Person a owl:Class",
    ):
        assert domain_class not in body, f"the connector redeclares {domain_class}"


# spec: CONN-STATIC-INFRA-CONTENT-R004
@pytest.mark.spec("CONN-STATIC-INFRA-CONTENT-R004")
def test_the_connector_never_tracks_a_person() -> None:
    for entry in _source_entries(SOURCES):
        assert "person" not in entry["record_type"].lower()
        assert "person" not in entry["mapping"]["ontology_class"].lower()
    for location in LOCATIONS:
        assert all("person" not in held.lower() for held in location.holds)
    body = (PKG / "ontology" / "static-infra-content.ttl").read_text(encoding="utf-8")
    assert ":Person" not in body
    for prompt_path in sorted((PKG / "prompts").glob("*.json")):
        document = json.loads(prompt_path.read_text(encoding="utf-8"))
        never = document["agent"]["guardrails"]["never"]
        assert any("natural person" in line for line in never), prompt_path
    skill = (PKG / "skills" / "static-infra-content-operations" / "SKILL.md").read_text(
        encoding="utf-8"
    )
    assert "never natural persons" in skill
