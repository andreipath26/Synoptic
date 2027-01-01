from pathlib import Path

from app.services.local_files import ingest_local_file


def test_local_file_ingestion_preserves_hash_and_path(tmp_path: Path):
    path = tmp_path / "note.md"
    path.write_text("Important local evidence", encoding="utf-8")
    items, metadata = ingest_local_file(path)
    assert items[0].summary == "Important local evidence"
    assert metadata["sha256"]
    assert metadata["path"] == str(path.resolve())
