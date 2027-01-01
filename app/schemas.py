from typing import Literal

from pydantic import BaseModel, Field, HttpUrl


class WorkspaceCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    description: str = ""
    topics: list[str] = Field(default_factory=list)


class WorkspaceUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = None
    topics: list[str] | None = None


class Workspace(BaseModel):
    id: int
    name: str
    description: str
    topics: list[str]
    created_at: str


class SourceCreate(BaseModel):
    name: str = Field(min_length=1, max_length=160)
    url: HttpUrl
    kind: Literal["rss", "webpage", "gdelt", "google_news", "usgs", "gdacs", "reliefweb", "json_api"] = "rss"
    publisher_country: str | None = Field(default=None, min_length=2, max_length=3)
    coverage_countries: list[str] = Field(default_factory=list)
    languages: list[str] = Field(default_factory=list)
    source_category: str = Field(default="unknown", max_length=80)
    primary_source: bool = False
    refresh_interval_minutes: int = Field(default=60, ge=1, le=10080)


class SourceUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=160)
    url: HttpUrl | None = None
    kind: Literal["rss", "webpage", "gdelt", "google_news", "usgs", "gdacs", "reliefweb", "json_api"] | None = None
    publisher_country: str | None = Field(default=None, min_length=2, max_length=3)
    coverage_countries: list[str] | None = None
    languages: list[str] | None = None
    source_category: str | None = Field(default=None, max_length=80)
    primary_source: bool | None = None
    refresh_interval_minutes: int | None = Field(default=None, ge=1, le=10080)


class Source(BaseModel):
    id: int
    workspace_id: int
    name: str
    url: str
    kind: str
    created_at: str
    last_checked_at: str | None = None
    last_success_at: str | None = None
    last_error: str | None = None
    consecutive_failures: int = 0
    etag: str | None = None
    last_modified: str | None = None
    next_attempt_at: str | None = None
    publisher_country: str | None = None
    coverage_countries: list[str] = Field(default_factory=list)
    languages: list[str] = Field(default_factory=list)
    source_category: str = "unknown"
    primary_source: bool = False
    refresh_interval_minutes: int = 60


class GoogleNewsSourceCreate(BaseModel):
    query: str = Field(min_length=1, max_length=300)
    language: str = Field(default="en", min_length=2, max_length=10)
    country: str = Field(default="US", min_length=2, max_length=3)
    refresh_interval_minutes: int = Field(default=60, ge=1, le=10080)


class Item(BaseModel):
    id: int
    workspace_id: int
    source_id: int
    title: str
    url: str
    summary: str
    published_at: str | None
    matched_topics: list[str]
    collected_at: str
    language: str | None = None
    script: str | None = None
    country: str | None = None
    region: str | None = None
    geographic_scope: str | None = None
    observation_type: str = "text"


class EvidenceCreate(BaseModel):
    item_id: int
    quote: str = Field(min_length=1, max_length=20_000)
    locator: str = Field(default="", max_length=500)


class ResearchQuestionCreate(BaseModel):
    question: str = Field(min_length=3, max_length=2_000)


class CommandRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2_000)
    confirm: bool = False


class IngestionResult(BaseModel):
    run_id: int
    sources: int
    fetched: int
    inserted: int
    errors: list[str] = Field(default_factory=list)
