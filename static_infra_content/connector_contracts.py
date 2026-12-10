"""What the static-infra surface declares: tool use, links, data locations and roles.

The SDK serves these as the `ontology://` contracts resource and answers "how
do I do task X" from them. Every tool is called by a step and named by a link.
The three catalogs hold geospatial-v1 classes (:Datacenter, :Dam,
:SubmarineCable), so each stream declares its mapping (CONN-STATIC-INFRA-
CONTENT-R002); this connector's own ontology holds only its sync-lifecycle
bookkeeping (CONN-STATIC-INFRA-CONTENT-R003), never a domain class.
"""

from scion_sdk.surface_contracts import (
    BusinessRole,
    DataLocation,
    Refusal,
    SurfaceLink,
    ToolStep,
    ToolUseContract,
)

CONTRACTS = (
    ToolUseContract(
        "read-static-infra-catalog",
        (
            ToolStep(
                "static_infra_content_get_datacenters",
                params=(),
                result=("catalog", "credit", "count", "records"),
                refusals=(
                    Refusal(
                        "CATALOG_UNREADABLE",
                        "the bundled catalog document is missing or malformed",
                    ),
                ),
            ),
            ToolStep(
                "static_infra_content_get_dams",
                params=(),
                result=("catalog", "credit", "count", "records"),
                refusals=(
                    Refusal(
                        "CATALOG_UNREADABLE",
                        "the bundled catalog document is missing or malformed",
                    ),
                ),
            ),
            ToolStep(
                "static_infra_content_get_submarine_cables",
                params=(),
                result=("catalog", "credit", "count", "records"),
                refusals=(
                    Refusal(
                        "CATALOG_UNREADABLE",
                        "the bundled catalog document is missing or malformed",
                    ),
                ),
            ),
        ),
    ),
)
LINKS = (
    SurfaceLink(
        "read-static-infra-catalog",
        tools=(
            "static_infra_content_get_datacenters",
            "static_infra_content_get_dams",
            "static_infra_content_get_submarine_cables",
        ),
        prompts=("static-infra-content-operator", "static-infra-content-steward"),
        skills=("static-infra-content-operations",),
    ),
)
LOCATIONS = (
    DataLocation(
        "static_infra_datacenter_catalog",
        ("Datacenter",),
        "static_infra_content/data",
        "static_infra_content_get_datacenters",
        federation_key="id",
    ),
    DataLocation(
        "static_infra_dam_catalog",
        ("Dam",),
        "static_infra_content/data",
        "static_infra_content_get_dams",
        federation_key="id",
    ),
    DataLocation(
        "static_infra_submarine_cable_catalog",
        ("SubmarineCable",),
        "static_infra_content/data",
        "static_infra_content_get_submarine_cables",
        federation_key="id",
    ),
)
ROLES = (BusinessRole("steward", tasks=("read-static-infra-catalog",)),)
