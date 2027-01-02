"""Single runtime version source shared by the API and packaging checks."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version as package_version


try:
    __version__ = package_version("synoptic")
except PackageNotFoundError:
    # Source checkouts are intentionally usable before an editable install.
    __version__ = "0.2.0"
