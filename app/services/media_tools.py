"""Optional media extraction hooks with explicit dependency failures."""

from __future__ import annotations

import importlib
import subprocess
import tempfile
from pathlib import Path
from typing import Any


class MediaToolError(ValueError):
    pass


class MediaDependencyError(MediaToolError):
    pass


def extract_keyframes(path: str | Path, *, interval_seconds: int = 30, limit: int = 20) -> list[dict[str, Any]]:
    """Extract bounded JPEG keyframes with ffmpeg when it is installed."""
    if interval_seconds < 1 or limit < 1:
        raise ValueError("interval_seconds and limit must be positive")
    source = Path(path)
    if not source.is_file():
        raise FileNotFoundError(str(source))
    with tempfile.TemporaryDirectory(prefix="synoptic-keyframes-") as directory:
        pattern = str(Path(directory) / "frame-%03d.jpg")
        try:
            result = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(source), "-vf", f"fps=1/{interval_seconds}", "-frames:v", str(limit), pattern], capture_output=True, text=True, timeout=120, check=False)
        except FileNotFoundError as exc:
            raise MediaDependencyError("keyframe extraction requires ffmpeg") from exc
        if result.returncode:
            raise MediaToolError(result.stderr.strip() or "ffmpeg keyframe extraction failed")
        return [{"path": str(frame), "index": index, "locator_type": "video_frame", "frame": index, "source": str(source)} for index, frame in enumerate(sorted(Path(directory).glob("frame-*.jpg")), start=1)]


def transcribe_audio(path: str | Path, *, model_name: str = "small") -> dict[str, Any]:
    """Transcribe locally with optional faster-whisper; never falls back to invented text."""
    try:
        module = importlib.import_module("faster_whisper")
    except ImportError as exc:
        raise MediaDependencyError("local speech-to-text requires the optional 'faster-whisper' package") from exc
    try:
        model = module.WhisperModel(model_name, device="cpu", compute_type="int8")
        segments, info = model.transcribe(str(path))
        records = [{"start": float(segment.start), "end": float(segment.end), "text": str(segment.text).strip()} for segment in segments]
        return {"language": getattr(info, "language", None), "segments": records, "source": str(path), "model": model_name}
    except Exception as exc:
        raise MediaToolError(f"speech-to-text failed: {exc}") from exc


def image_region_evidence(*, text: str, region: dict[str, Any], source: str, confidence: float = 1.0) -> dict[str, Any]:
    """Create inspectable OCR/annotation evidence for an explicitly supplied image region."""
    if not text.strip():
        raise ValueError("image-region evidence text must not be empty")
    if not isinstance(region, dict) or not region:
        raise ValueError("region must be a non-empty object")
    return {"quote": text.strip(), "locator_type": "image_region", "region": region, "source_url": source, "confidence": max(0.0, min(1.0, float(confidence))), "transformation": "image_region_extraction"}
