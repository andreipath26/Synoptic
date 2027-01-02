"""Small, inspectable adapters for repositories, webhooks, calendars, and telemetry."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any, Mapping
from urllib.parse import urlparse

import httpx

from app.services.rss import FeedItem, _hash_item


class ExtendedIngestionError(ValueError):
    pass


def _item(title: str, url: str, summary: str, *, published: str | None = None, observation_type: str = "event") -> FeedItem:
    return FeedItem(title=title[:500], url=url, summary=summary[:10_000], published_at=published, content_hash=_hash_item(url, title, summary))


def repository_api_url(repository_url: str) -> tuple[str, str]:
    parsed = urlparse(repository_url)
    parts = [part for part in parsed.path.strip("/").split("/") if part]
    if len(parts) < 2 or parsed.scheme not in {"http", "https"}:
        raise ExtendedIngestionError("Repository URL must identify an owner and repository")
    owner, repo = parts[0], parts[1].removesuffix(".git")
    host = parsed.netloc.casefold()
    if host in {"github.com", "www.github.com"}:
        return f"https://api.github.com/repos/{owner}/{repo}/events", "github"
    if "gitlab" in host:
        import urllib.parse
        return f"https://{parsed.netloc}/api/v4/projects/{urllib.parse.quote(owner + '/' + repo, safe='')}/events", "gitlab"
    if "forgejo" in host or "gitea" in host:
        return f"{parsed.scheme}://{parsed.netloc}/api/v1/repos/{owner}/{repo}/activities/feeds", "forgejo"
    raise ExtendedIngestionError("Unsupported forge host; supported public adapters are GitHub, GitLab, Forgejo, and Gitea")


def fetch_repository_events(repository_url: str, *, request_get=None, limit: int = 50) -> tuple[list[FeedItem], str]:
    endpoint, provider = repository_api_url(repository_url)
    getter = request_get or httpx.get
    response = getter(endpoint, headers={"Accept": "application/json", "User-Agent": "Synoptic/0.1"}, timeout=20)
    if response.status_code >= 400:
        raise ExtendedIngestionError(f"{provider} repository event request failed with HTTP {response.status_code}")
    payload = response.json()
    if not isinstance(payload, list):
        payload = payload.get("events", []) if isinstance(payload, Mapping) else []
    items = []
    for event in payload[:limit]:
        if not isinstance(event, Mapping):
            continue
        event_id = str(event.get("id") or event.get("action_name") or len(items))
        actor = event.get("actor") or event.get("author") or {}
        actor_name = actor.get("display_login") or actor.get("login") or actor.get("name") if isinstance(actor, Mapping) else str(actor)
        event_type = str(event.get("type") or event.get("action_name") or event.get("action") or "repository_event")
        created = event.get("created_at") or event.get("updated_at") or event.get("created")
        summary = f"{event_type} by {actor_name or 'unknown actor'}"
        items.append(_item(f"{provider.title()} repository event: {event_type}", f"{repository_url}#event={event_id}", summary, published=str(created) if created else None))
    return items, json.dumps(payload, ensure_ascii=False)


def normalize_webhook(payload: Mapping[str, Any], *, source_url: str, event_name: str | None = None) -> FeedItem:
    title = payload.get("title") or payload.get("name") or payload.get("action") or event_name or "Webhook event"
    url = payload.get("url") or payload.get("html_url") or payload.get("link") or source_url
    summary = payload.get("summary") or payload.get("description") or payload.get("message") or json.dumps(payload, ensure_ascii=False, sort_keys=True)
    published = payload.get("published_at") or payload.get("created_at") or payload.get("timestamp")
    return _item(str(title), str(url), str(summary), published=str(published) if published else None)


def normalize_telemetry(payload: Any, *, source_url: str) -> list[FeedItem]:
    records = payload if isinstance(payload, list) else payload.get("records", payload.get("data", [payload])) if isinstance(payload, Mapping) else []
    result = []
    for index, record in enumerate(records):
        if not isinstance(record, Mapping):
            continue
        timestamp = record.get("timestamp") or record.get("time") or record.get("observed_at")
        label = record.get("name") or record.get("metric") or record.get("type") or "Telemetry observation"
        summary = json.dumps(record, ensure_ascii=False, sort_keys=True)
        result.append(_item(str(label), f"{source_url}#telemetry={index + 1}", summary, published=str(timestamp) if timestamp else None, observation_type="telemetry"))
    return result
