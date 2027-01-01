"""On-demand Common Crawl CDX lookup.

This is a historical lookup connector, never a continuous bulk crawler. The
index URL is explicit so deployments can choose an available official index.
"""

import json
from dataclasses import dataclass
from typing import Callable
from urllib.parse import quote

import httpx


DEFAULT_INDEX = "https://index.commoncrawl.org/CC-MAIN-2025-30-index"


@dataclass(frozen=True)
class Capture:
    url: str
    timestamp: str | None
    status: str | None
    mime: str | None
    digest: str | None
    length: int | None
    offset: int | None
    filename: str | None
    index: str


def lookup(
    url_pattern: str,
    *,
    index_url: str = DEFAULT_INDEX,
    limit: int = 50,
    request_get: Callable = httpx.get,
) -> list[Capture]:
    if not url_pattern.strip():
        raise ValueError("url_pattern is required")
    if limit < 1 or limit > 1000:
        raise ValueError("limit must be between 1 and 1000")
    response = request_get(
        f"{index_url.rstrip('/')}/{quote(url_pattern, safe='*:/?=&')}",
        params={"output": "json", "filter": "status:200", "collapse": "digest", "limit": limit},
        timeout=30.0,
        follow_redirects=True,
        headers={"User-Agent": "Synoptic/0.1 (+https://github.com/andreipath26/Synoptic)"},
    )
    response.raise_for_status()
    captures: list[Capture] = []
    for line in response.text.splitlines():
        if not line.strip():
            continue
        record = json.loads(line)
        captures.append(Capture(
            url=str(record.get("url", "")),
            timestamp=record.get("timestamp"),
            status=record.get("status"),
            mime=record.get("mime"),
            digest=record.get("digest"),
            length=int(record["length"]) if record.get("length") not in (None, "") else None,
            offset=int(record["offset"]) if record.get("offset") not in (None, "") else None,
            filename=record.get("filename"),
            index=index_url,
        ))
    return captures
