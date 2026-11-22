#!/usr/bin/env python3
"""
PyShip-Kit Path Resolver (PyInstaller & Cross-Platform Safe)
Solves the #1 PyInstaller crash: FileNotFoundError for bundled assets/locales.
"""
import os
import sys
from pathlib import Path


def get_bundle_dir() -> Path:
    """Returns the root directory whether running from source or frozen PyInstaller bundle."""
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent.parent


def resource_path(relative_path: str) -> Path:
    """Resolves absolute path to bundled static resources (locales, icons, themes)."""
    return get_bundle_dir() / relative_path


def get_user_data_dir(app_name: str = "PyShipApp") -> Path:
    """Returns OS-standard writable directory for config.json and license.key."""
    if sys.platform == "win32":
        base = Path(os.getenv("APPDATA", Path.home() / "AppData" / "Roaming"))
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support"
    else:
        base = Path(os.getenv("XDG_CONFIG_HOME", Path.home() / ".config"))
    target = base / app_name
    target.mkdir(parents=True, exist_ok=True)
    return target
