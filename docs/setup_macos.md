# macOS Setup Guide

## 1. Install Python

Make sure you have **Python 3.9+**:
```bash
python3 --version
```
If not installed, download from [python.org](https://www.python.org/downloads/) or use Homebrew:
```bash
brew install python
```

## 2. Clone & Install Dependencies

```bash
git clone https://github.com/esat54/autotranslate.git
cd autotranslate
pip3 install -r requirements.txt
```

## 3. Grant Accessibility Permission

This app listens to mouse drag events globally and reads selected text.
macOS requires **Accessibility** access for this to work.

1. Open **System Settings**
2. Go to **Privacy & Security → Accessibility**
3. Click **+** and add **Terminal.app** (or your Python IDE like VS Code)
4. Toggle it **ON**

> **Note:** You must do this once. The system will prompt you automatically on first launch.

## 4. Run

```bash
python3 main.py
```

## Troubleshooting

| Problem | Solution |
|---|---|
| `CGEventTap` fails | Re-check Accessibility permission and restart Terminal |
| Chrome text not captured | App automatically falls back to Cmd+C clipboard method |
| `ModuleNotFoundError: pyobjc` | Run `pip3 install -r requirements.txt` again |
| App crashes on launch | Make sure you're on Python 3.9+ (`python3 --version`) |
