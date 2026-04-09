# Contributing to Auto-Translator

Thank you for considering contributing! Here's how to get started.

## Development Setup

```bash
git clone https://github.com/esat54/autotranslate.git
cd autotranslate
python -m venv venv
source venv/bin/activate    # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Running Tests

```bash
python -m pytest tests/ -v
```

## Project Structure

```
app/
  core/        — Config, settings manager, platform utilities
  engine/      — Text capture (per-platform) and translation logic
  ui/          — Tkinter windows, theme system
docs/          — Platform-specific setup guides
tests/         — Unit tests
main.py        — Entry point
```

## Adding a New Language Pair

Open `app/core/config.py` and add an entry to `LANG_PAIRS`:

```python
LANG_PAIRS = {
    "EN → TR": ("en", "tr"),
    "TR → EN": ("tr", "en"),
    "EN → DE": ("en", "de"),   # ← add here
}
```

## Coding Guidelines

- Python 3.9+ compatible
- No external UI frameworks (Tkinter only)
- `is_mac()` / `is_windows()` guards for platform-specific code
- Keep each module under 250 lines

## Opening Issues

- Include your OS + Python version
- Paste the full error traceback
- Describe steps to reproduce
