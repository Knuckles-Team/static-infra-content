"""The client declaration for a connector that makes no outbound calls.

The catalogs are bundled with the package and read from disk: there is no
outbound endpoint to authenticate to, so no auth scheme, TLS profile,
delegation, retries or credential rotation is declared, and no settings
variable is required. The SDK still serves the client per call through
``get_client``.
"""

from __future__ import annotations

from .api_client import Api


def get_client() -> Api:
    """Return the static-infra client over the bundled catalogs."""
    return Api()
