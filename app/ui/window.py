"""
app/ui/window.py — Ana pencere modülü.
"""
import threading
import time
import tkinter as tk
from tkinter import font as tkfont
from tkinter import ttk

from app.core.config import (
    WIN_WIDTH, WIN_MAX_HEIGHT, WIN_PADDING_X, WIN_PADDING_Y,
    WAIT_AFTER_MOUSE_UP, MIN_CHARS, MAX_CHARS,
    DEFAULT_SOURCE_LANG, DEFAULT_TARGET_LANG
)
from app.core.utils import get_font_family
from app.engine.capture import mouse_up_trigger, get_selected_text
from app.engine.translator import TranslationEngine
from app.ui.themes import get_theme


class FloatingTranslator(tk.Tk):

    def __init__(self):
        super().__init__()
        self._theme     = get_theme("dark")
        self._engine    = TranslationEngine(
            source=DEFAULT_SOURCE_LANG,
            target=DEFAULT_TARGET_LANG,
        )
        self._last_text = ""
        self._lock      = threading.Lock()
        self._pending   = {}

        self._setup_window()
        self._build_fonts()
        self._build_ui()
        self._apply_theme()
        self._initial_position()

        threading.Thread(target=self._worker, daemon=True).start()
        self._schedule_ui()

    def _setup_window(self):
        self.overrideredirect(True)
        self.attributes("-topmost", True)
        self.attributes("-alpha", 1.0)
        self.configure(bg=self._theme["bg"])
        self.resizable(False, False)

    def _initial_position(self):
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"{WIN_WIDTH}x200+{sw - WIN_WIDTH - 24}+{sh - 220}")

    def _build_fonts(self):
        family = get_font_family()
        def f(size, weight="normal", slant="roman"):
            return tkfont.Font(family=family, size=size, weight=weight, slant=slant)

        self._font_badge  = f(10, "bold")
        self._font_lang   = f(10, "bold")
        self._font_src    = f(11, "normal", "italic")
        self._font_trans  = f(15, "bold")
        self._font_btn    = f(14, "normal")
        self._font_copy   = f(14, "bold")

    def _build_ui(self):
        t = self._theme

        self._outer = tk.Frame(self, bg=t["border"], padx=1, pady=1)
        self._outer.pack(fill="both", expand=True)

        self._inner = tk.Frame(self._outer, bg=t["bg"],
                               padx=WIN_PADDING_X, pady=WIN_PADDING_Y)
        self._inner.pack(fill="both", expand=True)

        self._header = tk.Frame(self._inner, bg=t["bg"])
        self._header.pack(fill="x", pady=(0, 6))

        self._badge_lbl = tk.Label(
            self._header, text=f"● autotranslate",
            bg=t["bg"], fg=t["accent"],
            font=self._font_badge, anchor="w", cursor="fleur",
        )
        self._badge_lbl.pack(side="left")

        self._lang_btn = tk.Label(
            self._header, text="EN ⇄ TR",
            bg=t["bg_inner"], fg=t["text_dim"],
            font=self._font_lang, cursor="arrow",
            padx=8, pady=2
        )
        self._lang_btn.pack(side="left", padx=12)
        self._lang_btn.bind("<Enter>", lambda e: self._lang_btn.configure(fg=t["text"], bg=t["border"]))
        self._lang_btn.bind("<Leave>", lambda e: self._lang_btn.configure(fg=t["text_dim"], bg=t["bg_inner"]))
        self._lang_btn.bind("<Button-1>", lambda e: self._toggle_language())

        btn_frame = tk.Frame(self._header, bg=t["bg"])
        btn_frame.pack(side="right")

        self._close_btn = self._icon_btn(btn_frame, "✕", self.on_quit)
        self._close_btn.pack(side="left")

        self._divider_top = tk.Frame(self._inner, bg=t["accent"], height=2)
        self._divider_top.pack(fill="x", pady=(2, 6))

        self._src_var = tk.StringVar(value="")
        self._src_lbl = tk.Label(
            self._inner,
            textvariable=self._src_var,
            bg=t["bg"], fg=t["text_dim"],
            font=self._font_src,
            wraplength=WIN_WIDTH - WIN_PADDING_X * 2,
            justify="left", anchor="w",
        )
        self._src_lbl.pack(fill="x")

        self._divider_mid = tk.Frame(self._inner, bg=t["border"], height=1)
        self._divider_mid.pack(fill="x", pady=6)

        self._output_frame = tk.Frame(self._inner, bg=t["bg"])
        self._output_frame.pack(fill="both", expand=True)

        self._copy_btn = self._icon_btn(
            self._output_frame, "⎘", self._copy_translation, font=self._font_copy
        )
        self._copy_btn.pack(side="right", anchor="e", padx=(8, 0))

        self._trans_txt = tk.Text(
            self._output_frame,
            bg=t["bg"], fg=t["text"],
            font=self._font_trans,
            wrap="word",
            bd=0, highlightthickness=0, relief="flat",
            height=2
        )
        
        self._trans_txt.pack(side="left", fill="both", expand=True)
        self._set_trans_text("Çevirmek için metin seçin…")

        self._drag_x = self._drag_y = 0
        for w in (self, self._outer, self._inner, self._header, self._badge_lbl):
            w.bind("<ButtonPress-1>",  self._drag_start)
            w.bind("<B1-Motion>",      self._drag_move)

    def _set_trans_text(self, text: str):
        self._trans_txt.configure(state="normal")
        self._trans_txt.delete("1.0", tk.END)
        self._trans_txt.insert("1.0", text)
        self._trans_txt.configure(state="disabled")

    def _icon_btn(self, parent, text: str, cmd, font=None) -> tk.Label:
        t = self._theme
        if font is None:
            font = self._font_btn
            
        lbl = tk.Label(
            parent, text=text,
            bg=t["bg"], fg=t["text"],
            font=font, cursor="hand2"
        )
        lbl.bind("<Enter>", lambda e: lbl.configure(fg=t["accent"]))
        lbl.bind("<Leave>", lambda e: lbl.configure(fg=t["text"]))
        lbl.bind("<Button-1>", lambda e: cmd())
        return lbl

    def _toggle_language(self):
        src = self._engine.source
        tgt = self._engine.target
        self._engine.set_languages(tgt, src)
        
        new_text = "TR ⇄ EN" if tgt == "tr" else "EN ⇄ TR"
        self._lang_btn.configure(text=new_text)

    def _drag_start(self, event):
        self._drag_x = event.x_root - self.winfo_x()
        self._drag_y = event.y_root - self.winfo_y()

    def _drag_move(self, event):
        self.geometry(f"+{event.x_root - self._drag_x}+{event.y_root - self._drag_y}")

    def _apply_theme(self):
        t = self._theme
        self.configure(bg=t["bg"])
        self._outer.configure(bg=t["border"])
        self._inner.configure(bg=t["bg"])
        self._header.configure(bg=t["bg"])
        self._badge_lbl.configure(bg=t["bg"], fg=t["accent"])
        self._divider_top.configure(bg=t["accent"])
        self._divider_mid.configure(bg=t["border"])
        self._src_lbl.configure(bg=t["bg"], fg=t["text_dim"])
        self._output_frame.configure(bg=t["bg"])
        self._trans_txt.configure(
            bg=t["bg"], fg=t["text"], 
            selectbackground=t["accent"], selectforeground=t["bg"],
            insertbackground=t["accent"]
        )

        for lbl in (self._close_btn, self._copy_btn):
            lbl.configure(bg=t["bg"], fg=t["text"])
            lbl.bind("<Enter>", lambda e, b=lbl: b.configure(fg=t["accent"]))
            lbl.bind("<Leave>", lambda e, b=lbl: b.configure(fg=t["text"]))

        self._lang_btn.configure(bg=t["bg_inner"], fg=t["text_dim"])
        self._lang_btn.bind("<Enter>", lambda e: self._lang_btn.configure(fg=t["text"], bg=t["border"]))
        self._lang_btn.bind("<Leave>", lambda e: self._lang_btn.configure(fg=t["text_dim"], bg=t["bg_inner"]))

    def _copy_translation(self):
        text = self._trans_txt.get("1.0", tk.END).strip()
        if not text or text in ("Çevirmek için metin seçin…", "Çevriliyor…"):
            return
        try:
            self.clipboard_clear()
            self.clipboard_append(text)
            self._copy_btn.configure(fg=self._theme["success"])
            self.after(1500, lambda: self._copy_btn.configure(fg=self._theme["text"]))
        except Exception:
            pass

    def _worker(self):
        """Uygulamanın asenkron çalışan çeviri motorudur."""
        while True:
            mouse_up_trigger.wait()
            mouse_up_trigger.clear()
            time.sleep(WAIT_AFTER_MOUSE_UP)

            try:
                text = get_selected_text()

                if not text or len(text) < MIN_CHARS:
                    continue

                if len(text) > MAX_CHARS:
                    self._queue(
                        src=f"{text[:60]}…",
                        trans=f"[Çok uzun — en fazla {MAX_CHARS} karakter]",
                    )
                    continue

                if text == self._last_text:
                    continue
                self._last_text = text

                src_snippet = (text[:80] + "…") if len(text) > 80 else text

                self._queue(
                    src=src_snippet,
                    trans="Çevriliyor…",
                )

                translated = self._engine.translate(text)

                self._queue(
                    src=src_snippet,
                    trans=translated,
                )

            except Exception as exc:
                print(f"[Worker hatası] {exc}")

    def _queue(self, **kwargs):
        with self._lock:
            self._pending = kwargs

    def _schedule_ui(self):
        with self._lock:
            p = dict(self._pending)
            self._pending = {}

        if p:
            self._src_var.set(p.get("src", ""))
            if "trans" in p:
                self._set_trans_text(p["trans"])
            self._resize()

        self.after(60, self._schedule_ui)

    def _resize(self):
        trans = self._trans_txt.get("1.0", tk.END).strip()
        lines = max(2, len(trans) // 38 + trans.count("\n") + 1)
        
        display_lines = min(lines, 12)
        self._trans_txt.configure(height=display_lines)
        
        h = 100 + display_lines * 22
        h = min(h, WIN_MAX_HEIGHT)
        
        self.geometry(f"{WIN_WIDTH}x{h}")

    def on_quit(self, *_):
        self.destroy()
