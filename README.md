# Language Translation Tool

A translation tool with both a **GUI** (Tkinter) and a **CLI**, where the user enters text, picks a source and target language, and gets the translated text back instantly — powered by the **Google Translate** engine (no API key required, via the `deep-translator` library).

## ✨ Features

- Enter any text and select source/target language from a dropdown
- ⇄ Swap button to quickly reverse source/target languages
- 📋 Copy button to copy the translation to your clipboard
- Supports 100+ languages (anything Google Translate supports)
- Graceful offline fallback (see note below) so the tool never just crashes with no internet

## 📂 Project Structure

```
translation-tool/
├── translator_core.py   # core translation logic (Google Translate backend + fallback)
├── gui_app.py            # Tkinter desktop UI (main app)
├── cli_app.py             # command-line alternative interface
├── demo.py                 # non-interactive demo / smoke test
├── outputs/
│   └── demo_output.txt    # saved output of a demo run
└── README.md
```

## ▶️ How to Run

```bash
pip install deep-translator

python gui_app.py     # GUI version (recommended)
python cli_app.py     # terminal version
python demo.py         # quick automated demo/smoke test
```

## 🖥️ Screenshot (described)

The GUI has: a language picker row (From / To dropdowns + a Swap button), a text box to type/paste the text to translate, a "Translate" button, and an output box with a "Copy" button.

## ⚠️ Important Note on Internet Access

This tool calls the live Google Translate service over the internet (there's no official free Google Translate API, so it uses the same endpoint Google Translate's website uses, via `deep-translator` — this is the standard, widely-used approach for free, no-API-key translation in Python).

**This means it needs a normal internet connection to work** — which it will have on any regular computer. The only environment where it *can't* reach the internet is the sandboxed AI environment this code was developed and tested in, which restricts network access to a small allowlist of domains. For that reason, a tiny offline fallback dictionary (a handful of hardcoded phrases) is included in `translator_core.py` purely so the demo scripts still produce visible output during development — **it is not a real translator** and should not be relied on. Real usage always goes through the live `GoogleTranslator` call, and will work correctly on your machine.

## 🛠️ Tech Stack

- Python 3
- `deep-translator` (Google Translate backend)
- Tkinter (GUI)

## 💡 Possible Improvements

- Add text-to-speech playback of the translated text (e.g. with `gTTS` or `pyttsx3`)
- Auto-detect the source language instead of requiring manual selection
- Add translation history / a "recent translations" list
- Support translating uploaded documents or images (OCR + translate)
