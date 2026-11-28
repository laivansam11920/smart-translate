from collections.abc import Iterable

from smart_translate_background.app.core.types import WordType
from smart_translate_background.app.services.translate.translate import Translator


class Dictionary:

    word: str | list[str]

    def __init__(self, word: WordType) -> None:

        if not isinstance(word, (str, Iterable)):
            raise ValueError(f"Unknown word type: {type(word)}")

        if isinstance(word, str):
            if clean_word := word.strip():
                self.word = clean_word
                return

        elif isinstance(word, Iterable):

            clean_words: list[str] = [
                w.strip() for w in word if (isinstance(w, str) and w.strip())
            ]

            if clean_words:
                self.word = clean_words
                return

        raise ValueError("Word cannot be empty")

    def __getitem__(self, item): ...

    def get_word_info(self, word: WordType) -> dict[str, str]: ...

    def translate(self) -> str | list[str] | None:
        return Translator(self.word)

