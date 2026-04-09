"""
tests/test_translator.py — Unit tests for TranslationEngine.
"""
import pytest
from unittest.mock import patch, MagicMock
from app.engine.translator import TranslationEngine


class TestTranslationEngine:

    def test_init_default_languages(self):
        engine = TranslationEngine()
        assert engine.source == "en"
        assert engine.target == "tr"

    def test_init_custom_languages(self):
        engine = TranslationEngine(source="tr", target="en")
        assert engine.source == "tr"
        assert engine.target == "en"

    def test_set_languages_updates_pair(self):
        engine = TranslationEngine()
        engine.set_languages("tr", "en")
        assert engine.source == "tr"
        assert engine.target == "en"

    def test_set_languages_no_change_when_same(self):
        engine = TranslationEngine(source="en", target="tr")
        original_client = engine._client
        engine.set_languages("en", "tr")   # same pair — should not rebuild
        assert engine._client is original_client

    @patch("app.engine.translator.GoogleTranslator")
    def test_translate_returns_result(self, mock_gt_cls):
        mock_client = MagicMock()
        mock_client.translate.return_value = "Merhaba"
        mock_gt_cls.return_value = mock_client

        engine = TranslationEngine()
        result = engine.translate("Hello")
        assert result == "Merhaba"

    @patch("app.engine.translator.GoogleTranslator")
    def test_translate_handles_exception(self, mock_gt_cls):
        mock_client = MagicMock()
        mock_client.translate.side_effect = Exception("network error")
        mock_gt_cls.return_value = mock_client

        engine = TranslationEngine()
        result = engine.translate("Hello")
        assert result.startswith("[Çeviri hatası:")

    @patch("app.engine.translator.GoogleTranslator")
    def test_translate_empty_api_response(self, mock_gt_cls):
        mock_client = MagicMock()
        mock_client.translate.return_value = None
        mock_gt_cls.return_value = mock_client

        engine = TranslationEngine()
        result = engine.translate("Hello")
        assert result == "[Boş yanıt döndü]"

    @patch("app.engine.translator.GoogleTranslator")
    def test_translate_strips_input(self, mock_gt_cls):
        mock_client = MagicMock()
        mock_client.translate.return_value = "Merhaba"
        mock_gt_cls.return_value = mock_client

        engine = TranslationEngine()
        engine.translate("  Hello  ")
        mock_client.translate.assert_called_with("Hello")
