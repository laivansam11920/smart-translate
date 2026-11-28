from collections.abc import Iterable

from smart_translate_background.app.core.types import WordType
from smart_translate_background.app.services.translate.translate import Translator
from smart_translate_background.app.utils.clean_text import clean_text

class Dictionary:

    word: str | list[str]

    def __init__(self, word: WordType) -> None:

        if not isinstance(word, (str, Iterable)):
            raise ValueError(f"Unknown word type: {type(word)}")

        if clean_word := clean_text(word):
            self.word = clean_word
            return

        raise ValueError("Word cannot be empty")

    def __getitem__(self, item): ...

    def get_word_info(self, word: WordType) -> dict[str, str]: ...

    def translate(self) -> str | list[str] | None:
        return Translator(self.word)