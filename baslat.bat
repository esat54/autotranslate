@echo off
rem Windows için otomatik başlatma dosyası

echo =========================================
echo 🚀 Auto-Translator Baslatiliyor...
echo =========================================

rem Python kontrolü
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo X HATA: Python bulunamadi! Lutfen Python kurun (ve PATH'e ekleyin).
    pause
    exit /b
)

echo 📦 Gereksinimler kontrol ediliyor...
python -m pip install -r requirements.txt --quiet

echo ▶️ Uygulama aciliyor...
pythonw main.py
