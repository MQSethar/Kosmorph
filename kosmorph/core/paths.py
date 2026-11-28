"""Centralized platform-aware application directories for Kosmorph."""

from __future__ import annotations

import os
import sys
from pathlib import Path

_APP_NAME = "kosmorph"


def app_data_dir() -> Path:
    """Return the platform-appropriate app data directory.

    - Override: ``$KOSMORPH_HOME``
    - Windows: ``%LOCALAPPDATA%/kosmorph``
    - Linux/macOS: ``$XDG_DATA_HOME/kosmorph`` or ``~/.local/share/kosmorph``
    """
    override = os.getenv("KOSMORPH_HOME")
    if override:
        return Path(override)
    if sys.platform == "win32":
        base = Path(os.getenv("LOCALAPPDATA") or (Path.home() / "AppData" / "Local"))
    else:
        base = Path(os.getenv("XDG_DATA_HOME") or (Path.home() / ".local" / "share"))
    return base / _APP_NAME


def app_config_dir() -> Path:
    """Return the platform-appropriate app config directory.

    - Override: ``$KOSMORPH_HOME``
    - Windows: same as :func:`app_data_dir`
    - Linux/macOS: ``$XDG_CONFIG_HOME/kosmorph`` or ``~/.config/kosmorph``
    """
    override = os.getenv("KOSMORPH_HOME")
    if override:
        return Path(override)
    if sys.platform == "win32":
        return app_data_dir()
    base = Path(os.getenv("XDG_CONFIG_HOME") or (Path.home() / ".config"))
    return base / _APP_NAME


def plugins_dir() -> Path:
    """Return the external plugins directory under app data."""
    return app_data_dir() / "plugins"


def ensure_dir(path: Path) -> Path:
    """Create directory if it does not exist and return it."""
    path.mkdir(parents=True, exist_ok=True)
    return path
