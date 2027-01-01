import re


def normalise_topics(topics: list[str]) -> list[str]:
    return sorted({topic.strip().lower() for topic in topics if topic.strip()})


def match_topics(title: str, summary: str, topics: list[str]) -> list[str]:
    haystack = f"{title} {summary}".lower()
    return [
        topic for topic in normalise_topics(topics)
        if re.search(r"(?<!\\w)" + re.escape(topic) + r"(?!\\w)", haystack)
    ]
