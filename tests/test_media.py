import pytest

from app.services.media import inspect_media, media_observation, parse_captions, timestamp_observations


class Response:
    def __init__(self, *, status_code=200, headers=None, text="", url="https://example.test/video-page"):
        self.status_code = status_code
        self.headers = headers or {}
        self.text = text
        self.url = url

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(f"HTTP {self.status_code}")


def test_remote_direct_media_uses_head_metadata_without_getting_media(monkeypatch):
    calls = []

    def head(*args, **kwargs):
        calls.append("head")
        return Response(headers={"content-type": "video/mp4", "x-duration": "01:02:03"}, url="https://cdn.example.test/report.mp4")

    def get(*args, **kwargs):
        calls.append("get")
        raise AssertionError("direct media bytes must not be fetched")

    monkeypatch.setattr("app.services.media.httpx.head", head)
    monkeypatch.setattr("app.services.media.httpx.get", get)
    result = inspect_media("https://cdn.example.test/report.mp4")
    assert calls == ["head"]
    assert result.title == "report"
    assert result.content_type == "video/mp4"
    assert result.duration_seconds == 3723
    assert result.media_type == "video"


def test_remote_page_extracts_jsonld_title_duration_and_caption_links(monkeypatch):
    page = '''<html><head><meta property="og:title" content="Field briefing"><script type="application/ld+json">{"@type":"VideoObject","name":"JSON-LD briefing","duration":"PT1M2S","contentUrl":"/media/briefing.webm","transcript":"/briefing.txt"}</script></head><body><track kind="captions" src="/briefing.vtt"></body></html>'''
    monkeypatch.setattr("app.services.media.httpx.head", lambda *a, **k: Response(headers={"content-type": "text/html"}))
    monkeypatch.setattr("app.services.media.httpx.get", lambda *a, **k: Response(headers={"content-type": "text/html"}, text=page))
    result = inspect_media("https://example.test/watch/123")
    assert result.title == "Field briefing"
    assert result.url == "https://example.test/media/briefing.webm"
    assert result.duration_seconds == 62
    assert result.captions_url == "https://example.test/briefing.vtt"
    assert result.transcript_url == "https://example.test/briefing.txt"


def test_local_media_metadata_is_available_without_optional_libraries(tmp_path, monkeypatch):
    path = tmp_path / "interview.mp3"
    path.write_bytes(b"not decoded; metadata inspection must remain safe")
    monkeypatch.setattr("app.services.media._optional_local_metadata", lambda p: {})
    monkeypatch.setattr("app.services.media._ffprobe_metadata", lambda p: {})
    result = inspect_media(path)
    assert result.source_kind == "local"
    assert result.local_path == str(path)
    assert result.title == "interview"
    assert result.content_type == "audio/mpeg"
    assert result.size_bytes == path.stat().st_size
    assert result.modified_at


def test_timestamp_ready_observations_preserve_media_provenance():
    # Build a metadata object through the public constructor-independent path.
    from app.services.media import MediaMetadata
    media = MediaMetadata("https://example.test/briefing.mp4", "Briefing", "video/mp4", "video", 120)
    observation = media_observation(media, timestamp_start=12, timestamp_end=18, summary="Statement made during briefing")
    assert observation.observation_type == "media"
    assert observation.timestamp_start == 12
    assert observation.timestamp_end == 18
    assert observation.media["duration_seconds"] == 120
    assert observation.content_hash
    assert timestamp_observations(media, [(0, None), (30, 45)])[1].timestamp_end == 45


def test_timestamp_end_cannot_precede_start():
    from app.services.media import MediaMetadata
    media = MediaMetadata("https://example.test/a.mp3", "Audio", "audio/mpeg", "audio")
    with pytest.raises(ValueError):
        media_observation(media, timestamp_start=10, timestamp_end=9)


def test_webvtt_transcript_is_ingested_as_timestamped_observations():
    from app.services.media import MediaMetadata
    media = MediaMetadata("https://example.test/briefing.mp4", "Briefing", "video/mp4", "video")
    items = parse_captions("WEBVTT\n\n00:00:01.000 --> 00:00:03.500\nRoad is blocked.\n\n00:00:04.000 --> 00:00:06.000\nAid convoy delayed.", "https://example.test/briefing.vtt", media=media)
    assert len(items) == 2
    assert "Road is blocked." in items[0].summary
    assert "[1s–3.5s]" in items[0].summary
    assert items[0].url.endswith("#t=1")

