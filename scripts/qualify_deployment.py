#!/usr/bin/env python3
"""Static deployment qualification for the P0-021..P0-026 batch."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def fail(message: str) -> None:
    raise SystemExit(f"deployment qualification failed: {message}")


def main() -> int:
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    dockerfile = (ROOT / "Dockerfile").read_text(encoding="utf-8")
    compose = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
    workflow = (ROOT / ".github/workflows/build-deb.yml").read_text(encoding="utf-8")
    deb_builder = (ROOT / "packaging/deb/build-deb.sh").read_text(encoding="utf-8")
    launcher = (ROOT / "packaging/deb/synoptic").read_text(encoding="utf-8")
    lock = (ROOT / "requirements.lock").read_text(encoding="utf-8")

    version = re.search(r'^version = "([^"]+)"$', pyproject, re.MULTILINE)
    if not version or version.group(1) != "0.2.0":
        fail("pyproject version is missing or unexpected")
    if 'version="0.2.0"' in (ROOT / "app/main.py").read_text(encoding="utf-8"):
        fail("API version is hard-coded instead of using app.version")
    for image in ("node:22-alpine@sha256:", "python:3.12-slim-bookworm@sha256:"):
        if image not in dockerfile:
            fail(f"Docker base image is not digest-pinned: {image}")
    for required in ('USER synoptic', 'HEALTHCHECK ', 'ENTRYPOINT ["/app/packaging/container/entrypoint.sh"]', 'requirements.lock'):
        if required not in dockerfile:
            fail(f"Dockerfile missing {required}")
    if '"127.0.0.1:8000:8000"' not in compose:
        fail("Compose must bind the published port to loopback")
    if "user:" in compose:
        fail("Compose must not override the image non-root user")
    if "Architecture: all" in deb_builder or 'DEB_ARCH=all is invalid' not in deb_builder:
        fail("Debian architecture guard is missing")
    for required in ("SOURCE_DATE_EPOCH", "requirements.lock", "touch --date", "root-owner-group"):
        if required not in deb_builder:
            fail(f"Debian reproducibility control missing: {required}")
    for required in ("flock -x", "START_TICKS", "mv -f", "proc/$pid/stat"):
        if required not in launcher:
            fail(f"PID safety control missing: {required}")
    if not all(name in lock for name in ("fastapi==", "pypdf==", "python-docx==", "odfpy==")):
        fail("locked runtime/document dependencies are incomplete")
    if not all(name in pyproject for name in ("media =", "ocr =", "dev =", "mypy", "bandit", "pip-audit")):
        fail("optional or development dependency declarations are incomplete")
    permissions = re.search(r"permissions:\n((?:  .*\n)+)", workflow)
    if not permissions or "contents: read" not in permissions.group(1) or "write" in permissions.group(1):
        fail("workflow permissions are broader than read-only contents")
    if "release" in workflow.lower():
        fail("qualification workflow must not create releases on every push")
    if "manage_database.py" not in workflow or "qualify_deployment.py" not in workflow:
        fail("CI is missing deployment and migration qualification")
    manifest = json.loads((ROOT / "ROADMAP_ARCHIVE_MANIFEST.json").read_text(encoding="utf-8"))
    if not manifest.get("files"):
        fail("archive manifest is empty")
    print("P0-021..P0-026 deployment qualification passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
