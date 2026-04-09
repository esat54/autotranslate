"""
app/core/config.py — Application-wide constants.
These are the hard-coded defaults. User preferences are stored in settings.py.
"""

APP_NAME    = "Auto-Translator"
APP_VERSION = "3.0.0"

# ── Window ──────────────────────────────────────────────────────────────────
WIN_WIDTH      = 420
WIN_MAX_HEIGHT = 380
WIN_PADDING_X  = 14
WIN_PADDING_Y  = 12

# ── Translation defaults (can be overridden by SettingsManager) ─────────────
DEFAULT_SOURCE_LANG = "en"
DEFAULT_TARGET_LANG = "tr"

LANG_PAIRS = {
    "EN → TR": ("en", "tr"),
    "TR → EN": ("tr", "en"),
}

# ── Capture behaviour ────────────────────────────────────────────────────────
MIN_CHARS            = 2
MAX_CHARS            = 2000
DRAG_MIN_PX          = 8      # drag shorter than this is treated as a click
WAIT_AFTER_MOUSE_UP  = 0.20   # seconds to wait after mouse-up before reading
CLIPBOARD_RESTORE_S  = 3.0    # seconds before restoring original clipboard

# ── History ──────────────────────────────────────────────────────────────────
MAX_HISTORY_ITEMS = 20

# ── Font ─────────────────────────────────────────────────────────────────────
FONT_FAMILY     = "SF Pro Display"   # macOS; falls back to system font on Win
FONT_SIZE_SRC   = 10
FONT_SIZE_TRANS = 14
FONT_SIZE_META  = 9
FONT_SIZE_BADGE = 8
