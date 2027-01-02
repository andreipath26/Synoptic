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

SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-$(git -C "$ROOT_DIR" log -1 --format=%ct 2>/dev/null || date +%s)}"
export SOURCE_DATE_EPOCH

python3 -m venv "$BUILD_VENV"
"$BUILD_VENV/bin/python" -m pip install --upgrade pip
"$BUILD_VENV/bin/python" -m pip install --no-cache-dir -r "$ROOT_DIR/requirements.lock"
"$BUILD_VENV/bin/python" -m pip install --no-cache-dir --no-deps "$ROOT_DIR"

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

# Vendor the complete isolated runtime environment built from pyproject.toml.
# This avoids accidental imports from the build host and keeps the package
# capability set identical to the Docker [documents] installation.
mkdir -p "$STAGE/$PACKAGE/usr/lib/synoptic/vendor"
VENDOR_DIR="$STAGE/$PACKAGE/usr/lib/synoptic/vendor" \
  BUILD_PYTHON="$BUILD_VENV/bin/python" python3 - <<'PY'
import os
import shutil
import site
from pathlib import Path

destination = Path(os.environ["VENDOR_DIR"])
build_python = Path(os.environ["BUILD_PYTHON"])
site_packages = Path(
    os.popen(f'"{build_python}" -c "import site; print(site.getsitepackages()[0])"').read().strip()
)
if not site_packages.is_dir():
    raise SystemExit(f"Isolated site-packages directory is unavailable: {site_packages}")

for entry in site_packages.iterdir():
    target = destination / entry.name
    if entry.is_dir():
        shutil.copytree(entry, target, dirs_exist_ok=True)
    else:
        shutil.copy2(entry, target)

manifest = destination / "BUILD-MANIFEST.txt"
manifest.write_text(
    os.popen(f'"{build_python}" -m pip freeze --all').read(),
    encoding="utf-8",
)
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
set -eu
if ! command -v update-desktop-database >/dev/null 2>&1; then
  echo "synoptic: desktop-file-utils is required to finish installation" >&2
  exit 1
fi
update-desktop-database /usr/share/applications
EOF
chmod 0755 "$STAGE/$PACKAGE/DEBIAN/postinst"

cp "$ROOT_DIR/packaging/deb/synoptic" "$STAGE/$PACKAGE/usr/bin/synoptic"
cp "$ROOT_DIR/packaging/deb/synoptic.desktop" "$STAGE/$PACKAGE/usr/share/applications/"
cp "$ROOT_DIR/packaging/deb/synoptic.svg" "$STAGE/$PACKAGE/usr/share/icons/hicolor/scalable/apps/"
chmod 0755 "$STAGE/$PACKAGE/usr/bin/synoptic"

# Normalize metadata before dpkg-deb so two builds from the same source and
# lockfile have identical bytes. dpkg-deb honors SOURCE_DATE_EPOCH.
find "$STAGE/$PACKAGE" -exec touch --date="@$SOURCE_DATE_EPOCH" {} +

# --root-owner-group normalizes archive ownership without requiring the build
# host to permit chown inside its temporary filesystem.
dpkg-deb --build --root-owner-group "$STAGE/$PACKAGE" "$OUTPUT" >/dev/null
echo "$OUTPUT"
