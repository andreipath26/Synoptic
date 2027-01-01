"""Conservative deterministic entity and relationship extraction."""

import re
from itertools import combinations


ENTITY_PATTERN = re.compile(r"\b(?:[A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,3}|[A-Z]{2,}[A-Z0-9-]*)\b")


def extract_entities(text: str) -> list[dict]:
    found = []
    seen = set()
    for match in ENTITY_PATTERN.finditer(text or ""):
        value = " ".join(match.group(0).split())
        key = value.casefold()
        if key in seen or len(value) < 3:
            continue
        seen.add(key)
        found.append({"name": value, "entity_type": "possible_named_entity", "start": match.start(), "end": match.end(), "confidence": 0.5})
    return found


def relationships_for_item(item_id: int, text: str) -> list[dict]:
    entities = extract_entities(text)
    return [
        {"item_id": item_id, "left": left["name"], "right": right["name"], "relation": "co-mentioned", "confidence": 0.5}
        for left, right in combinations(entities, 2)
    ]
