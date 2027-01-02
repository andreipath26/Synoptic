"""Central outbound URL policy for user-configured network sources.

This is a Phase 0 safety boundary. It blocks obvious local/private targets and
malformed URLs before any connector performs a request. DNS resolution and
workspace-specific allowlists remain future hardening work.
"""
import ipaddress
from urllib.parse import urlparse


class OutboundURLPolicyError(ValueError):
    pass


def validate_public_http_url(value: str) -> str:
    parsed = urlparse(str(value))
    if parsed.scheme not in {"http", "https"}:
        raise OutboundURLPolicyError("Only HTTP and HTTPS outbound URLs are allowed")
    if parsed.username or parsed.password:
        raise OutboundURLPolicyError("Outbound URLs must not contain embedded credentials")
    hostname = (parsed.hostname or "").rstrip(".").lower()
    if not hostname:
        raise OutboundURLPolicyError("Outbound URL must include a hostname")
    if hostname in {"localhost", "localhost.localdomain"} or hostname.endswith(".local"):
        raise OutboundURLPolicyError("Local hostnames are not allowed for outbound requests")
    try:
        address = ipaddress.ip_address(hostname)
    except ValueError:
        address = None
    if address is not None and (
        address.is_private
        or address.is_loopback
        or address.is_link_local
        or address.is_multicast
        or address.is_reserved
        or address.is_unspecified
    ):
        raise OutboundURLPolicyError("Private or special-purpose IP targets are not allowed")
    return str(value)
