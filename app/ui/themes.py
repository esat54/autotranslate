"""
app/ui/themes.py — Dark and Light colour palettes.

Each theme is a plain dict. The UI reads colours from the active theme dict
so switching is as simple as swapping the reference.
"""

DARK: dict = {
    "bg":           "#12121E",
    "bg_inner":     "#1A1A2E",
    "border":       "#252540",
    "accent":       "#E94560",
    "accent_hover": "#FF6178",
    "text":         "#EAEAEA",
    "text_dim":     "#8888AA",
    "text_bright":  "#FFFFFF",
    "success":      "#2ECC71",
    "warning":      "#F39C12",
    "btn_bg":       "#252540",
    "btn_fg":       "#EAEAEA",
    "btn_hover":    "#35355A",
    "entry_bg":     "#1A1A2E",
    "entry_fg":     "#EAEAEA",
    "scrollbar":    "#35355A",
    "name":         "dark",
}

LIGHT: dict = {
    "bg":           "#F5F5F5",
    "bg_inner":     "#FFFFFF",
    "border":       "#DDDDDD",
    "accent":       "#E94560",
    "accent_hover": "#C73352",
    "text":         "#1A1A2E",
    "text_dim":     "#666688",
    "text_bright":  "#000000",
    "success":      "#27AE60",
    "warning":      "#E67E22",
    "btn_bg":       "#E8E8F0",
    "btn_fg":       "#1A1A2E",
    "btn_hover":    "#D5D5E8",
    "entry_bg":     "#FFFFFF",
    "entry_fg":     "#1A1A2E",
    "scrollbar":    "#CCCCDD",
    "name":         "light",
}

THEMES: dict[str, dict] = {
    "dark":  DARK,
    "light": LIGHT,
}


def get_theme(name: str) -> dict:
    """Return the theme dict for the given name (defaults to dark)."""
    return THEMES.get(name, DARK)
