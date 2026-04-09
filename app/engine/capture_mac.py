"""
app/engine/capture_mac.py — macOS text capture.

Strategy 1: AXUIElement  (native apps — Terminal, TextEdit, Xcode, …)
Strategy 2: CGEventTap + Cmd+C  (Chrome, Electron apps, …)
"""
import sys
import time
import threading
from app.core.config import CLIPBOARD_RESTORE_S, DRAG_MIN_PX

# ── Lazy imports so Windows doesn't crash on import ──────────────────────────
try:
    import ApplicationServices as AS
    import Quartz
    import AppKit
    _AVAILABLE = True
except ImportError:
    _AVAILABLE = False

# ── Shared state ─────────────────────────────────────────────────────────────
mouse_up_trigger = threading.Event()
_mouse_down_pos  = None

# ── Accessibility ─────────────────────────────────────────────────────────────

def check_accessibility_permission() -> bool:
    if not _AVAILABLE:
        return False
    return bool(AS.AXIsProcessTrustedWithOptions({"AXTrustedCheckOptionPrompt": True}))


def _get_text_via_ax() -> str:
    """Read selected text through Accessibility API."""
    if not _AVAILABLE:
        return ""
    try:
        sys_elem = AS.AXUIElementCreateSystemWide()
        err, focused = AS.AXUIElementCopyAttributeValue(sys_elem, "AXFocusedUIElement", None)
        if err != AS.kAXErrorSuccess or focused is None:
            return ""
        err, selected = AS.AXUIElementCopyAttributeValue(focused, "AXSelectedText", None)
        if err != AS.kAXErrorSuccess:
            return ""
        return selected.strip() if isinstance(selected, str) else ""
    except Exception:
        return ""

# ── Clipboard Fallback ────────────────────────────────────────────────────────

def _get_clipboard() -> str:
    if not _AVAILABLE:
        return ""
    try:
        pb   = AppKit.NSPasteboard.generalPasteboard()
        text = pb.stringForType_(AppKit.NSPasteboardTypeString)
        return text if isinstance(text, str) else ""
    except Exception:
        return ""


def _set_clipboard(text: str):
    if not _AVAILABLE:
        return
    try:
        pb = AppKit.NSPasteboard.generalPasteboard()
        pb.clearContents()
        pb.setString_forType_(text, AppKit.NSPasteboardTypeString)
    except Exception:
        pass


def _simulate_cmd_c():
    """Simulate ⌘C keypress in the active app."""
    if not _AVAILABLE:
        return
    src      = Quartz.CGEventSourceCreate(Quartz.kCGEventSourceStateHIDSystemState)
    key_down = Quartz.CGEventCreateKeyboardEvent(src, 8, True)   # 8 = 'c'
    key_up   = Quartz.CGEventCreateKeyboardEvent(src, 8, False)
    Quartz.CGEventSetFlags(key_down, Quartz.kCGEventFlagMaskCommand)
    Quartz.CGEventSetFlags(key_up,   Quartz.kCGEventFlagMaskCommand)
    Quartz.CGEventPost(Quartz.kCGHIDEventTap, key_down)
    Quartz.CGEventPost(Quartz.kCGHIDEventTap, key_up)


def _get_text_via_clipboard() -> str:
    old = _get_clipboard()
    _simulate_cmd_c()
    time.sleep(0.15)
    new = _get_clipboard()
    if new and new != old:
        if old:
            def _restore():
                time.sleep(CLIPBOARD_RESTORE_S)
                _set_clipboard(old)
            threading.Thread(target=_restore, daemon=True).start()
        return new.strip()
    return old.strip() if new == old else ""


def get_selected_text() -> str:
    """Public API: return the currently selected text on screen."""
    text = _get_text_via_ax()
    return text if text else _get_text_via_clipboard()

# ── CGEventTap ────────────────────────────────────────────────────────────────

def _event_callback(proxy, event_type, event, refcon):
    global _mouse_down_pos
    if not _AVAILABLE:
        return event
    if event_type == Quartz.kCGEventLeftMouseDown:
        loc = Quartz.CGEventGetLocation(event)
        _mouse_down_pos = (loc.x, loc.y)
    elif event_type == Quartz.kCGEventLeftMouseUp:
        if _mouse_down_pos is not None:
            loc = Quartz.CGEventGetLocation(event)
            dx  = loc.x - _mouse_down_pos[0]
            dy  = loc.y - _mouse_down_pos[1]
            if (dx*dx + dy*dy) ** 0.5 >= DRAG_MIN_PX:
                mouse_up_trigger.set()
        _mouse_down_pos = None
    return event


def start_capture():
    """Start the CGEventTap in a daemon thread."""
    if not _AVAILABLE:
        print("[WARN] macOS frameworks not available.")
        return

    def _run():
        mask = (
            Quartz.CGEventMaskBit(Quartz.kCGEventLeftMouseDown) |
            Quartz.CGEventMaskBit(Quartz.kCGEventLeftMouseUp)
        )
        tap = Quartz.CGEventTapCreate(
            Quartz.kCGSessionEventTap,
            Quartz.kCGHeadInsertEventTap,
            Quartz.kCGEventTapOptionListenOnly,
            mask, _event_callback, None,
        )
        if tap is None:
            print("[WARN] CGEventTap failed — check Accessibility permissions.")
            while True:
                time.sleep(0.5)
                mouse_up_trigger.set()
            return
        src  = Quartz.CFMachPortCreateRunLoopSource(None, tap, 0)
        loop = Quartz.CFRunLoopGetCurrent()
        Quartz.CFRunLoopAddSource(loop, src, Quartz.kCFRunLoopCommonModes)
        Quartz.CGEventTapEnable(tap, True)
        print("[✓] macOS event listener active")
        Quartz.CFRunLoopRun()

    threading.Thread(target=_run, daemon=True).start()
