"""Safe local-file and directory ingestion helpers."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from app.services.documents import parse_document, UnsupportedDocumentError
from app.services.media import MEDIA_SUFFIXES, inspect_media, media_observation


MAX_FILE_BYTES = 25 * 1024 * 1024


def ingest_local_file(path: str | Path, *, max_bytes: int = MAX_FILE_BYTES) -> tuple[list, dict[str, Any]]:
    file_path = Path(path).expanduser().resolve()
    if not file_path.is_file():
        raise FileNotFoundError(str(file_path))
    if file_path.stat().st_size > max_bytes:
        raise ValueError(f"File exceeds the {max_bytes} byte import limit")
    if file_path.suffix.casefold() in MEDIA_SUFFIXES:
        media = inspect_media(file_path)
        item = media_observation(media)
        metadata = media.to_dict()
        metadata["path"] = str(file_path)
        return [item], metadata
    payload = file_path.read_bytes()
    items, metadata = parse_document(file_path.name, payload)
    metadata["path"] = str(file_path)
    return items, metadata


def ingest_directory(path: str | Path, *, max_files: int = 500) -> tuple[list, list[dict[str, Any]]]:
    root = Path(path).expanduser().resolve()
    if not root.is_dir():
        raise NotADirectoryError(str(root))
    items, metadata = [], []
    for file_path in sorted(root.rglob("*")):
        if not file_path.is_file() or len(metadata) >= max_files:
            continue
        try:
            found, info = ingest_local_file(file_path)
        except (UnsupportedDocumentError, UnicodeError, ValueError):
            continue
        items.extend(found)
        metadata.append(info)
    return items, metadata
