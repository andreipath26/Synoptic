import io
import zipfile

from app.services.documents import normalize_document
from app.services.extended_ingestion import normalize_telemetry, normalize_webhook, repository_api_url
from app.services.media_tools import image_region_evidence


def test_extended_documents_calendar_and_archive_are_bounded():
    events = normalize_document(b"BEGIN:VCALENDAR\nBEGIN:VEVENT\nSUMMARY:Inspection\nDTSTART:20270101T120000Z\nEND:VEVENT\nEND:VCALENDAR", filename="events.ics")
    assert events[0].title == "Inspection"
    archive = io.BytesIO()
    with zipfile.ZipFile(archive, "w") as bundle:
        bundle.writestr("note.txt", "Archived evidence")
    extracted = normalize_document(archive.getvalue(), filename="bundle.zip")
    assert extracted[0].summary == "Archived evidence"


def test_repository_webhook_and_telemetry_adapters_are_inspectable():
    endpoint, provider = repository_api_url("https://github.com/example/project")
    assert provider == "github" and endpoint.endswith("/events")
    webhook = normalize_webhook({"action": "opened", "message": "Issue opened"}, source_url="https://example.test/hook")
    assert webhook.title == "opened"
    telemetry = normalize_telemetry({"records": [{"metric": "temperature", "value": 12, "timestamp": "2027-01-01T00:00:00Z"}]}, source_url="https://example.test/telemetry")
    assert telemetry[0].title == "temperature"
    evidence = image_region_evidence(text="label", region={"x": 1, "y": 2, "width": 10, "height": 5}, source="file:///image.png")
    assert evidence["locator_type"] == "image_region"
