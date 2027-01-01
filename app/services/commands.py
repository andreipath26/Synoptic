import re
from dataclasses import dataclass, field


@dataclass
class Command:
    intent: str
    slots: dict[str, str] = field(default_factory=dict)
    requires_confirmation: bool = False
    explanation: str = ""


def interpret(text: str) -> Command:
    normalized = " ".join(text.strip().lower().split())
    if normalized in {"help", "what can i say", "commands"}:
        return Command("help", explanation="List available deterministic commands.")
    if normalized in {"update", "refresh", "run update", "refresh sources"} or re.search(r"\b(run|start|update|refresh)\b.*\b(update|sources|feeds)\b", normalized):
        return Command("ingest", explanation="Run a collection pass for the active workspace.")
    match = re.match(r"(?:search|find)\s+(?:for\s+)?(.+)", normalized)
    if match:
        return Command("search", {"query": match.group(1)}, explanation="Search indexed observations.")
    match = re.match(r"(?:add|follow)\s+(?:this\s+)?source\s+(https?://\S+)", normalized)
    if match:
        return Command("add_source", {"url": match.group(1)}, explanation="Add a source URL.")
    match = re.match(r"(?:ask|research|investigate)\s+(.+)", normalized)
    if match:
        return Command("question", {"question": match.group(1)}, explanation="Create a research question.")
    if re.search(r"\b(show|list)\b.*\b(source|feed)s?\b", normalized):
        return Command("list_sources", explanation="List configured sources.")
    if re.search(r"\bwhat changed\b|\blatest activity\b|\bshow updates\b", normalized):
        return Command("recent", explanation="Show the latest observations.")
    if re.search(r"\b(delete|remove)\b", normalized):
        return Command("unsupported", requires_confirmation=True, explanation="Destructive commands require a dedicated confirmed action.")
    return Command("unknown", explanation="No deterministic command matched this input.")


def help_text() -> list[str]:
    return [
        "Search for <terms>",
        "Show what changed",
        "List sources",
        "Run update",
        "Add source https://example.org/feed.xml",
        "Research <question>",
    ]
