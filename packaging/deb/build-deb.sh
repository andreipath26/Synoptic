#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
VERSION="${1:-$(sed -n 's/^version = "\([^"]*\)"/\1/p' "$ROOT_DIR/pyproject.toml" | head -n1)}"
ARCH="${DEB_ARCH:-$(dpkg --print-architecture 2>/dev/null || echo amd64)}"
if [[ "$ARCH" == "all" ]]; then
  echo "DEB_ARCH=all is invalid because the package vendors native Python dependencies" >&2
  exit 2
fi
PACKAGE="synoptic_${VERSION}_${ARCH}"
OUTPUT="$ROOT_DIR/synoptic_${VERSION}_${ARCH}.deb"
STAGE="$(mktemp -d)"
BUILD_VENV="$(mktemp -d)"
trap 'rm -rf "$STAGE" "$BUILD_VENV"' EXIT

python3 -m venv "$BUILD_VENV"
"$BUILD_VENV/bin/python" -m pip install --upgrade pip
"$BUILD_VENV/bin/python" -m pip install --no-cache-dir "$ROOT_DIR[docs]"

(cd "$ROOT_DIR/frontend" && npm ci && npm run build)

mkdir -p "$STAGE/$PACKAGE/DEBIAN"
mkdir -p "$STAGE/$PACKAGE/usr/lib/synoptic" \
  "$STAGE/$PACKAGE/usr/bin" \
  "$STAGE/$PACKAGE/usr/share/applications" \
  "$STAGE/$PACKAGE/usr/share/icons/hicolor/scalable/apps"

cp -a "$ROOT_DIR/app" "$STAGE/$PACKAGE/usr/lib/synoptic/"
cp -a "$ROOT_DIR/frontend/dist" "$STAGE/$PACKAGE/usr/lib/synoptic/frontend-dist"
cp "$ROOT_DIR/README.md" "$STAGE/$PACKAGE/usr/lib/synoptic/"
find "$STAGE/$PACKAGE" -type d -name __pycache__ -prune -exec rm -rf {} +

# Vendor the exact runtime environment created from the project metadata.
# Keeping the build in an isolated virtual environment prevents accidental
# imports from unrelated packages installed on the build host.
mkdir -p "$STAGE/$PACKAGE/usr/lib/synoptic/vendor"
VENDOR_DIR="$STAGE/$PACKAGE/usr/lib/synoptic/vendor" \
  BUILD_PYTHON="$BUILD_VENV/bin/python" python3 - <<'PY'
import importlib.util
import os
import shutil
from pathlib import Path

destination = Path(os.environ["VENDOR_DIR"])
python = os.environ["BUILD_PYTHON"]
modules = [
    "fastapi", "starlette", "pydantic", "pydantic_core", "annotated_doc",
    "typing_extensions", "anyio", "idna", "certifi", "httpcore",
    "httpx", "h11", "uvicorn", "click", "dotenv", "websockets", "watchfiles",
    "httptools", "uvloop", "yaml", "feedparser", "socksio",
    "multipart", "feedparser_sgmllib", "pypdf", "docx", "lxml", "odf",
]
for name in modules:
    spec = importlib.util.find_spec(name)
    if not spec or not spec.origin:
        raise SystemExit(f"Required build dependency is unavailable: {name}")
    source = Path(spec.origin)
    if spec.submodule_search_locations:
        target = destination / name
        shutil.copytree(source.parent, target, dirs_exist_ok=True)
    else:
        shutil.copy2(source, destination / source.name)

freeze = os.environ["VENDOR_DIR"] + "/BUILD-MANIFEST.txt"
os.system(f"{python} -m pip freeze --all > {freeze}")
PY
find "$STAGE/$PACKAGE/usr/lib/synoptic" -type d -name __pycache__ -prune -exec rm -rf {} +

cat > "$STAGE/$PACKAGE/DEBIAN/control" <<EOF
Package: synoptic
Version: $VERSION
Section: utils
Priority: optional
Architecture: $ARCH
Depends: python3 (>= 3.11), xdg-utils, desktop-file-utils
Maintainer: Synoptic contributors
Description: Synoptic information monitoring workspace
 A free-first, user-configurable workspace for collecting, researching, and
 following material from sources selected by the user.
EOF

cat > "$STAGE/$PACKAGE/DEBIAN/postinst" <<'EOF'
#!/bin/sh
set -e
update-desktop-database /usr/share/applications >/dev/null
exit 0
EOF
chmod 0755 "$STAGE/$PACKAGE/DEBIAN/postinst"

cp "$ROOT_DIR/packaging/deb/synoptic" "$STAGE/$PACKAGE/usr/bin/synoptic"
cp "$ROOT_DIR/packaging/deb/synoptic.desktop" "$STAGE/$PACKAGE/usr/share/applications/"
cp "$ROOT_DIR/packaging/deb/synoptic.svg" "$STAGE/$PACKAGE/usr/share/icons/hicolor/scalable/apps/"
chmod 0755 "$STAGE/$PACKAGE/usr/bin/synoptic"

dpkg-deb --build --root-owner-group "$STAGE/$PACKAGE" "$OUTPUT" >/dev/null
echo "$OUTPUT"
