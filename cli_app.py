"""
Command-line interface for the translation tool (alternative to the GUI).

Usage:
    python cli_app.py
"""
from translator_core import translate_text, get_supported_languages


def main():
    print("=" * 55)
    print(" Language Translation Tool (CLI)")
    print(" Type 'quit' to exit, 'langs' to list language codes")
    print("=" * 55)

    languages = get_supported_languages()

    while True:
        text = input("\nText to translate: ").strip()
        if text.lower() == "quit":
            break
        if text.lower() == "langs":
            for name, code in list(languages.items())[:30]:
                print(f"  {name}: {code}")
            print("  ... (and more)")
            continue
        if not text:
            continue

        source = input("Source language code (e.g. en): ").strip() or "en"
        target = input("Target language code (e.g. es): ").strip() or "es"

        result = translate_text(text, source=source, target=target)
        print(f"\n>>> {result.text}")
        if result.used_offline_fallback:
            print("    (used offline fallback - no internet detected)")


if __name__ == "__main__":
    main()
