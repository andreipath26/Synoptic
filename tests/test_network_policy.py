import pytest

from app.services.network_policy import OutboundURLPolicyError, validate_public_http_url


@pytest.mark.parametrize(
    "url",
    [
        "http://127.0.0.1:8000",
        "http://10.0.0.1/data",
        "http://169.254.169.254/latest",
        "http://localhost/data",
        "http://service.local/data",
        "https://user:password@example.test/data",
        "ftp://example.test/data",
    ],
)
def test_outbound_policy_rejects_private_or_unsafe_targets(url: str) -> None:
    with pytest.raises(OutboundURLPolicyError):
        validate_public_http_url(url)


def test_outbound_policy_accepts_public_hostname() -> None:
    assert validate_public_http_url("https://example.test/data") == "https://example.test/data"
