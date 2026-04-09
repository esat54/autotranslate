#!/bin/bash
# macOS ve Linux için otomatik başlatma betiği

echo "========================================="
echo "🚀 Auto-Translator Başlatılıyor..."
echo "========================================="

# Python kontrolü
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "❌ HATA: Python bulunamadı! Lütfen Python 3 kurun. (Tavsiye: brew install python)"
    exit 1
fi

echo "📦 Gereksinimler kontrol ediliyor..."
$PYTHON_CMD -m pip install -r requirements.txt --quiet

echo "▶️ Uygulama açılıyor..."
$PYTHON_CMD main.py
