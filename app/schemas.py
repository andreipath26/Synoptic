from typing import Literal

from pydantic import BaseModel, Field, HttpUrl


class WorkspaceCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    description: str = ""
    topics: list[str] = Field(default_factory=list)


class Workspace(BaseModel):
    id: int
    name: str
    description: str
    topics: list[str]
    created_at: str


class SourceCreate(BaseModel):
    name: str = Field(min_length=1, max_length=160)
    url: HttpUrl
    kind: Literal["rss", "webpage"] = "rss"


class SourceUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=160)
    url: HttpUrl | None = None
    kind: Literal["rss", "webpage"] | None = None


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


class IngestionResult(BaseModel):
    run_id: int
    sources: int
    fetched: int
    inserted: int
    errors: list[str] = Field(default_factory=list)
