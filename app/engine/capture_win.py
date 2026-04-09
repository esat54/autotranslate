"""
app/engine/capture_win.py — Windows text capture.

Strategy: Global hotkey (Ctrl+Shift+T) triggers Ctrl+C simulation,
then reads the clipboard. No admin rights required.

For automatic background listening (requires 'keyboard' with admin rights),
install: pip install keyboard

The hotkey approach works reliably on Windows without any special permissions.
"""
import time
import threading

try:
    import pyperclip
    _PYPERCLIP_OK = True
except ImportError:
    _PYPERCLIP_OK = False

try:
    import keyboard as kb
    _KEYBOARD_OK = True
except ImportError:
    _KEYBOARD_OK = False

# Shared trigger event consumed by the main worker
mouse_up_trigger = threading.Event()

# ── Clipboard helpers ─────────────────────────────────────────────────────────

def get_clipboard() -> str:
    """Read current clipboard text."""
    if not _PYPERCLIP_OK:
        return ""
    try:
        return pyperclip.paste() or ""
    except Exception:
        return ""


def set_clipboard(text: str):
    """Write text to clipboard."""
    if not _PYPERCLIP_OK:
        return
    try:
        pyperclip.copy(text)
    except Exception:
        pass


def _simulate_ctrl_c():
    """Simulate Ctrl+C in the currently focused window."""
    if not _KEYBOARD_OK:
        return
    kb.send("ctrl+c")


def get_selected_text() -> str:
    """
    Capture selected text on Windows via Ctrl+C simulation.
    Saves and restores the previous clipboard content.
    """
    if not _PYPERCLIP_OK or not _KEYBOARD_OK:
        return ""

    old = get_clipboard()
    _simulate_ctrl_c()
    time.sleep(0.18)          # wait for clipboard update
    new = get_clipboard()

    if new and new != old:
        # Restore old clipboard in background
        if old:
            def _restore():
                time.sleep(3.0)
                set_clipboard(old)
            threading.Thread(target=_restore, daemon=True).start()
        return new.strip()

    return ""


# ── Hotkey Listener ───────────────────────────────────────────────────────────

def check_dependencies() -> bool:
    if not _PYPERCLIP_OK:
        print("[WARN] pyperclip not installed. Run: pip install pyperclip")
    if not _KEYBOARD_OK:
        print("[WARN] keyboard not installed. Run: pip install keyboard")
    return _PYPERCLIP_OK and _KEYBOARD_OK


def start_capture(hotkey: str = "ctrl+shift+t"):
    """
    Register a global hotkey that — when pressed — fires the mouse_up_trigger.
    The user selects text, then presses the hotkey to translate it.
    """
    if not check_dependencies():
        return

    def _on_hotkey():
        mouse_up_trigger.set()

    try:
        kb.add_hotkey(hotkey, _on_hotkey, suppress=False)
        print(f"[✓] Windows hotkey listener active ({hotkey})")
    except Exception as e:
        print(f"[WARN] Could not register hotkey: {e}")
        print("      Try running as Administrator for global key capture.")
