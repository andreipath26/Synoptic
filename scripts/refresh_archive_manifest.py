"""Create or verify the authoritative tracked-file hash manifest."""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "ROADMAP_ARCHIVE_MANIFEST.json"


def tracked_files() -> list[str]:
    result = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, check=True, capture_output=True, text=True
    )
    return [path for path in result.stdout.splitlines() if path and path != MANIFEST.name]


def build_manifest() -> dict[str, object]:
    files = {}
    for relative in tracked_files():
        path = ROOT / relative
        if path.is_file():
            files[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
    return {"format": 1, "generated_from": "git ls-files", "files": dict(sorted(files.items()))}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    expected = build_manifest()
    if args.write:
        MANIFEST.write_text(json.dumps(expected, indent=2) + "\n", encoding="utf-8")
        return 0
    if not MANIFEST.exists():
        raise SystemExit("ROADMAP_ARCHIVE_MANIFEST.json is missing; run with --write")
    actual = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if actual != expected:
        raise SystemExit("ROADMAP_ARCHIVE_MANIFEST.json is stale; run with --write")
    print(f"Archive manifest verified: {len(expected['files'])} tracked files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
