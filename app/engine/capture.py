"""
app/engine/capture.py — Platform dispatcher.

Import this module everywhere; it will delegate to the correct
platform implementation automatically.
"""
import threading
from app.core.utils import is_mac, is_windows

# ── Lazy platform import ──────────────────────────────────────────────────────
if is_mac():
    from app.engine.capture_mac import (
        start_capture,
        get_selected_text,
        mouse_up_trigger,
        check_accessibility_permission,
    )
elif is_windows():
    from app.engine.capture_win import (
        start_capture,
        get_selected_text,
        mouse_up_trigger,
    )
    def check_accessibility_permission() -> bool:
        return True   # Not applicable on Windows
else:
    # Linux / other — clipboard-only fallback
    mouse_up_trigger = threading.Event()

    def check_accessibility_permission() -> bool:
        return True

    def get_selected_text() -> str:
        try:
            import pyperclip
            return pyperclip.paste() or ""
        except Exception:
            return ""

    def start_capture(hotkey: str = "ctrl+shift+t"):
        print("[INFO] Linux detected — using hotkey fallback.")
        try:
            import keyboard as kb
            kb.add_hotkey(hotkey, lambda: mouse_up_trigger.set(), suppress=False)
            print(f"[✓] Linux hotkey listener active ({hotkey})")
        except Exception as e:
            print(f"[WARN] keyboard not available: {e}")
