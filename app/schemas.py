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
    kind: Literal["rss", "atom", "webpage", "gdelt", "google_news", "usgs", "gdacs", "reliefweb", "weather", "firms", "json_api", "repository", "webhook", "calendar", "telemetry", "auto", "csv", "xml", "cap", "sitemap", "text", "markdown", "json", "xlsx", "pptx", "zip", "file"] = "rss"
    publisher_country: str | None = Field(default=None, min_length=2, max_length=3)
    coverage_countries: list[str] = Field(default_factory=list)
    languages: list[str] = Field(default_factory=list)
    source_category: str = Field(default="unknown", max_length=80)
    source_family: str = Field(default="other", max_length=80)
    data_role: str = Field(default="observation", max_length=80)
    modality: str = Field(default="text", max_length=40)
    access_mode: str = Field(default="public", max_length=40)
    public_access: bool = True
    requires_api_key: bool = False
    license_notes: str = Field(default="", max_length=1_000)
    primary_source: bool = False
    refresh_interval_minutes: int = Field(default=60, ge=1, le=10080)


class SourceUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=160)
    url: HttpUrl | None = None
    kind: Literal["rss", "atom", "webpage", "gdelt", "google_news", "usgs", "gdacs", "reliefweb", "weather", "firms", "json_api", "repository", "webhook", "calendar", "telemetry", "auto", "csv", "xml", "cap", "sitemap", "text", "markdown", "json", "xlsx", "pptx", "zip", "file"] | None = None
    publisher_country: str | None = Field(default=None, min_length=2, max_length=3)
    coverage_countries: list[str] | None = None
    languages: list[str] | None = None
    source_category: str | None = Field(default=None, max_length=80)
    source_family: str | None = Field(default=None, max_length=80)
    data_role: str | None = Field(default=None, max_length=80)
    modality: str | None = Field(default=None, max_length=40)
    access_mode: str | None = Field(default=None, max_length=40)
    public_access: bool | None = None
    requires_api_key: bool | None = None
    license_notes: str | None = Field(default=None, max_length=1_000)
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
    source_family: str = "other"
    data_role: str = "observation"
    modality: str = "text"
    access_mode: str = "public"
    public_access: bool = True
    requires_api_key: bool = False
    license_notes: str = ""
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
    evidence_type: str = Field(default="quote", max_length=40)
    locator_type: str = Field(default="text", max_length=40)
    source_url: HttpUrl | None = None
    page: int | None = Field(default=None, ge=1)
    timestamp_start: float | None = Field(default=None, ge=0)
    timestamp_end: float | None = Field(default=None, ge=0)
    transformation: str = Field(default="direct_observation", max_length=120)
    confidence: float = Field(default=1.0, ge=0, le=1)
    evidence_role: Literal["observation", "extraction", "inference", "model_output", "user_note"] = "observation"
    origin: Literal["source", "parser", "model", "user", "derived"] = "source"
    model_name: str | None = Field(default=None, max_length=160)
    created_by: str | None = Field(default=None, max_length=160)
    parent_evidence_id: int | None = None


class ClaimCreate(BaseModel):
    statement: str = Field(min_length=3, max_length=20_000)
    status: str = Field(default="open", max_length=40)
    origin: str = Field(default="user", max_length=40)
    confidence: float | None = Field(default=None, ge=0, le=1)
    notes: str = Field(default="", max_length=20_000)
    evidence_ids: list[int] = Field(default_factory=list)
    evidence_stances: dict[int, str] = Field(default_factory=dict)


class AnnotationCreate(BaseModel):
    body: str = Field(min_length=1, max_length=20_000)
    annotation_type: str = Field(default="note", max_length=60)
    target_type: str = Field(default="item", max_length=30)
    target_id: int


class WorkflowCreate(BaseModel):
    name: str | None = Field(default=None, max_length=160)
    title: str | None = Field(default=None, max_length=160)
    description: str = Field(default="", max_length=20_000)
    status: str | None = Field(default=None, max_length=40)
    scope: str = Field(default="", max_length=5_000)
    started_at: str | None = None
    ended_at: str | None = None
    current_assessment: str = Field(default="", max_length=20_000)
    config: dict = Field(default_factory=dict)


class WorkflowLinkCreate(BaseModel):
    target_type: str = Field(max_length=40)
    target_id: int
    relation: str = Field(default="related", max_length=80)
    note: str = Field(default="", max_length=5_000)


class WorkflowTaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=300)
    description: str = Field(default="", max_length=10_000)
    due_at: str | None = None


class ResearchQuestionCreate(BaseModel):
    question: str = Field(min_length=3, max_length=2_000)


class CommandRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2_000)
    confirm: bool = False
    action: str = Field(default="execute", pattern="^(execute|preview|confirm|cancel)$")
    session_id: str | None = Field(default=None, max_length=64)
    confirmation_token: str | None = Field(default=None, max_length=256)


class IngestionResult(BaseModel):
    run_id: int
    sources: int
    fetched: int
    inserted: int
    errors: list[str] = Field(default_factory=list)
