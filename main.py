"""
main.py — Cross-platform entry point for Auto-Translator.

Usage:
    python main.py      (terminal output)
    pythonw main.py     (no console window)
"""
import sys

from app.core.utils import is_mac, is_windows, platform_name
from app.engine.capture import start_capture, check_accessibility_permission
from app.ui.window import FloatingTranslator

def main():
    print("=" * 56)
    print(f"  Auto-Translator v3.0  —  {platform_name()}")
    print("=" * 56)

    app = FloatingTranslator()

    # ── Platform-specific startup ────────────────────────────────────────────
    if is_mac():
        if not check_accessibility_permission():
            print(
                "\n[!] WARNING: Accessibility permissions missing!\n"
                "    System Settings -> Privacy & Security -> Accessibility\n"
                "    Enable Terminal (or your Python IDE) and restart.\n"
            )
        start_capture()
        print("[✓] macOS event listener active")

    elif is_windows():
        start_capture(hotkey="ctrl+shift+t")
        print("[ℹ] Select text and press CTRL+SHIFT+T to translate")

    else:
        # Linux / other
        start_capture(hotkey="ctrl+shift+t")
        print("[ℹ] Select text and press CTRL+SHIFT+T to translate")

    print("[ℹ] Drag the window to reposition it")
    print("[ℹ] Press Escape or click ✕ to exit\n")

    # Start main event loop
    app.mainloop()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
