from smart_translate_background.app.core.types import WordType


def clean_text(text: WordType) -> str | list[str]:

    if isinstance(text, str):
        return text.strip().lower()
    return [w.strip() for w in text if (isinstance(w, str) and w.strip())]
