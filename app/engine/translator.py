"""
app/engine/translator.py — Translation wrapper around deep-translator.

Supports EN↔TR language pairs. The active pair is read from SettingsManager
so it can be changed at runtime without restarting.
"""
from deep_translator import GoogleTranslator


class TranslationEngine:
    """
    Thin wrapper around GoogleTranslator that respects the current
    source/target language settings.
    """

    def __init__(self, source: str = "en", target: str = "tr"):
        self._source = source
        self._target = target
        self._client = None

    # ── Public ────────────────────────────────────────────────────────────────

    def translate(self, text: str) -> str:
        """Translate *text* and return the translated string."""
        try:
            if self._client is None:
                self._client = self._build_client()
            result = self._client.translate(text.strip())
            return result or "[Boş yanıt döndü]"
        except Exception as exc:
            return f"[Çeviri hatası: {exc}]"

    def set_languages(self, source: str, target: str):
        """Hot-swap the language pair without restarting the app."""
        if source != self._source or target != self._target:
            self._source = source
            self._target = target
            self._client = None  # Force rebuild on next background translation

    @property
    def source(self) -> str:
        return self._source

    @property
    def target(self) -> str:
        return self._target

    # ── Private ───────────────────────────────────────────────────────────────

    def _build_client(self) -> GoogleTranslator:
        return GoogleTranslator(source=self._source, target=self._target)
