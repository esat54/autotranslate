"""
app/core/utils.py — Cross-platform helper utilities.
"""
import sys
import platform


def is_mac() -> bool:
    return sys.platform == "darwin"


def is_windows() -> bool:
    return sys.platform == "win32"


def is_linux() -> bool:
    return sys.platform.startswith("linux")


def platform_name() -> str:
    return platform.system()


def get_font_family() -> str:
    """Return a sensible system font for each platform."""
    if is_mac():
        return "SF Pro Display"
    elif is_windows():
        return "Segoe UI"
    else:
        return "Ubuntu"
