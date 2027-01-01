import json

import pytest

from app.services.documents import (
    DocumentDependencyError,
    DocumentFormatError,
    DocumentObservation,
    ingest_document,
    normalize_document,
)
from app.services.rss import FeedItem


def test_plain_text_and_markdown_are_feed_items_with_line_locators():
    text = normalize_document("First line\nSecond line", filename="notes.txt", source_url="https://example.test/notes")
    markdown = normalize_document("# Research title\n\n**Important** finding", filename="notes.md", source_url="https://example.test/notes.md")

    assert isinstance(text[0], FeedItem)
    assert isinstance(text[0], DocumentObservation)
    assert text[0].title == "notes"
    assert text[0].locator_metadata["locator"] == "lines 1-2"
    assert markdown[0].title == "Research title"
    assert "Important finding" in markdown[0].summary
    assert markdown[0].locator_metadata["document_type"] == "markdown"


def test_html_extraction_uses_title_and_ignores_script_and_style():
    items = normalize_document(
        "<html><head><title>Field report</title><style>ignore</style></head>"
        "<body><h1>Heading</h1><p>Useful <b>evidence</b>.</p><script>ignore()</script></body></html>",
        filename="report.html",
        source_url="https://example.test/report",
    )

    assert len(items) == 1
    assert items[0].title == "Field report"
    assert "Useful evidence." in items[0].summary
    assert "ignore" not in items[0].summary
    assert items[0].locator_metadata["locator_type"] == "document"


def test_csv_normalization_returns_one_observation_per_row():
    items = normalize_document(
        "name,date,description\nFlood warning,2027-01-01,Water rising\nRoad closed,2027-01-02,Bridge blocked\n",
        filename="alerts.csv",
        source_url="https://example.test/alerts.csv",
    )

    assert [item.title for item in items] == ["Flood warning", "Road closed"]
    assert items[0].locator_metadata["locator"] == "row 2"
    assert items[1].locator_metadata["row"] == 3
    assert items[0].published_at == "2027-01-01"


def test_json_normalization_supports_common_envelope_and_json_path():
    items = normalize_document(
        json.dumps({"results": [{"id": "a", "title": "Alpha", "summary": "One"}, {"id": "b", "name": "Beta", "value": 2}]}),
        filename="records.json",
        source_url="https://example.test/records.json",
    )

    assert [item.title for item in items] == ["Alpha", "Beta"]
    assert items[0].url.endswith("#record-1")
    assert items[0].locator_metadata["locator"] == "$.results[0]"
    assert '"value": 2' in items[1].summary


def test_ingest_document_reads_local_file(tmp_path):
    path = tmp_path / "local.md"
    path.write_text("# Local\n\nContent", encoding="utf-8")

    item = ingest_document(path)[0]

    assert item.title == "Local"
    assert item.url.startswith("file://")


def test_optional_format_has_clear_typed_dependency_error(monkeypatch):
    def blocked(name):
        if name == "pypdf":
            raise ImportError("blocked for test")
        raise AssertionError(f"unexpected optional import: {name}")

    monkeypatch.setattr("app.services.documents.importlib.import_module", blocked)
    with pytest.raises(DocumentDependencyError, match="PDF ingestion requires.*pypdf"):
        normalize_document(b"%PDF-1.7", filename="report.pdf")


def test_invalid_structured_documents_raise_typed_format_errors():
    with pytest.raises(DocumentFormatError, match="Invalid JSON"):
        normalize_document("not json", filename="broken.json")
    with pytest.raises(DocumentFormatError, match="no header"):
        normalize_document("", filename="broken.csv")
    with pytest.raises(DocumentFormatError, match="Unsupported"):
        normalize_document(b"data", filename="data.bin")


def test_image_ocr_uses_optional_tesseract_and_preserves_locator(monkeypatch):
    class Result:
        returncode = 0
        stderr = ""

    def fake_run(command, **kwargs):
        output = __import__("pathlib").Path(command[2] + ".txt")
        output.write_text("Text recovered from image", encoding="utf-8")
        return Result()

    monkeypatch.setattr("app.services.documents.subprocess.run", fake_run)
    items = normalize_document(b"image bytes", filename="map.png", source_url="file:///map.png")
    assert items[0].summary == "Text recovered from image"
    assert items[0].locator_metadata["extraction"] == "ocr"
