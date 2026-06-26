"""
Non-interactive demo for the translation tool.

In a normal environment with internet access, this calls the real
Google Translate API via deep-translator and will translate any text
into any supported language. In network-restricted environments (like
this project's automated testing sandbox), it gracefully falls back to
a tiny built-in dictionary for a handful of common phrases, just so the
demo always produces output.
"""
import os
from translator_core import translate_text

OUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")
os.makedirs(OUT_DIR, exist_ok=True)

DEMO_CASES = [
    ("Hello", "en", "es"),
    ("Hello", "en", "fr"),
    ("Hello", "en", "hi"),
    ("Thank you", "en", "fr"),
    ("Good morning", "en", "es"),
    ("Goodbye", "en", "hi"),
]

if __name__ == "__main__":
    lines = []
    for text, src, tgt in DEMO_CASES:
        result = translate_text(text, source=src, target=tgt)
        line = f"[{src}->{tgt}] \"{text}\"  =>  \"{result.text}\"  (backend: {result.source_used})"
        print(line)
        lines.append(line)

    with open(os.path.join(OUT_DIR, "demo_output.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
        f.write(
            "\n\nNOTE: 'offline_fallback' / 'unavailable' backends mean this run had no "
            "internet access (e.g. a restricted sandbox). On a normal machine with internet, "
            "the backend will be 'google_translate' and ANY text/language pair will work, "
            "not just the phrases shown here.\n"
        )
    print(f"\nSaved to {os.path.join(OUT_DIR, 'demo_output.txt')}")
