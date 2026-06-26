"""
Translator core logic.
-----------------------
Uses Google Translate (via the `deep-translator` library, no API key
needed) as the primary backend. This calls translate.google.com over the
internet, so it needs normal internet access to work (it will work out of
the box on your own machine).

A tiny offline phrase dictionary is included purely as a fallback/demo so
the tool still produces *some* output in network-restricted environments
(such as automated sandboxes) — this is NOT meant to be a real translation
engine, just a safety net so the script never crashes with no internet.
"""

from deep_translator import GoogleTranslator

# Small offline fallback dictionary - only used if the live API call fails
# (e.g. no internet). Real usage should always go through GoogleTranslator.
_OFFLINE_FALLBACK = {
    ("en", "es"): {
        "hello": "hola", "how are you": "cómo estás", "thank you": "gracias",
        "good morning": "buenos días", "goodbye": "adiós",
    },
    ("en", "fr"): {
        "hello": "bonjour", "how are you": "comment vas-tu", "thank you": "merci",
        "good morning": "bonjour", "goodbye": "au revoir",
    },
    ("en", "hi"): {
        "hello": "नमस्ते", "how are you": "आप कैसे हैं", "thank you": "धन्यवाद",
        "good morning": "सुप्रभात", "goodbye": "अलविदा",
    },
}


class TranslationResult:
    def __init__(self, text, source_used, used_offline_fallback):
        self.text = text
        self.source_used = source_used
        self.used_offline_fallback = used_offline_fallback

    def __repr__(self):
        return self.text


def translate_text(text: str, source: str, target: str) -> TranslationResult:
    """
    Translate `text` from `source` language code to `target` language code.
    Tries the live Google Translate API first; falls back to a tiny offline
    dictionary only if that fails (e.g. no internet connection), so the
    tool degrades gracefully instead of crashing.
    """
    if not text.strip():
        return TranslationResult("", "none", False)

    try:
        translated = GoogleTranslator(source=source, target=target).translate(text)
        return TranslationResult(translated, "google_translate", False)
    except Exception as e:
        # Fall back to the tiny offline dictionary for known phrases only
        key = (source, target)
        lookup = _OFFLINE_FALLBACK.get(key, {})
        normalized = text.strip().lower()
        if normalized in lookup:
            return TranslationResult(lookup[normalized], "offline_fallback", True)
        return TranslationResult(
            f"[Translation unavailable - no internet connection. Original text: {text}]",
            "unavailable",
            True,
        )


def get_supported_languages():
    """Returns a dict of {language_name: language_code}."""
    return GoogleTranslator().get_supported_languages(as_dict=True)


if __name__ == "__main__":
    # Quick manual test
    result = translate_text("Hello, how are you?", source="en", target="es")
    print(f"Backend used: {result.source_used}")
    print(f"Translation: {result.text}")
