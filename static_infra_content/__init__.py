"""MCP connector for bundled static-infrastructure catalogs."""

from scion_sdk.connector import Connector

from .api_client import Api
from .auth import get_client

connector = Connector(
    api=Api,
    get_client=get_client,
    instructions=(
        "Read the bundled static-infrastructure catalogs: datacenters, dams "
        "and submarine cables. The catalogs are finite snapshots bundled "
        "with the package — never invent a record a catalog does not hold, "
        "and credit the source per the catalog's credit line."
    ),
)
