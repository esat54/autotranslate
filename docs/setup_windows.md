# Windows Setup Guide

## 1. Install Python

Download **Python 3.9+** from [python.org](https://www.python.org/downloads/windows/).

> ✅ During installation, check **"Add Python to PATH"**

Verify:
```cmd
python --version
```

## 2. Clone & Install Dependencies

```cmd
git clone https://github.com/esat54/autotranslate.git
cd autotranslate
pip install -r requirements.txt
```

## 3. Run

```cmd
python main.py
```

Or to run without a console window:
```cmd
pythonw main.py
```

## 4. How to Use on Windows

Unlike macOS, Windows doesn't support automatic text detection on mouse drag.  
Instead, use the **global hotkey** (default: `Ctrl+Shift+T`):

1. Select text anywhere (browser, Word, Notepad, etc.)
2. Press **Ctrl+Shift+T**
3. The translation appears in the floating window

You can change the hotkey in **Settings (⚙)** inside the app.

## 5. Permissions

On most Windows setups, no special permissions are needed.  
If the hotkey doesn't work, try running the app **as Administrator**:

- Right-click `main.py` → **Run as administrator**

## Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError: keyboard` | Run `pip install keyboard` |
| `ModuleNotFoundError: pyperclip` | Run `pip install pyperclip` |
| Hotkey not working | Try running as Administrator |
| Nothing happens on hotkey | Make sure text is selected *before* pressing hotkey |
