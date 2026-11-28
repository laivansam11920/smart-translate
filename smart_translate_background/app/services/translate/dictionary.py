from collections.abc import Iterable

from smart_translate_background.app.core.typing import WordType
from smart_translate_background.app.extensions.google_translate import translator


class Dictionary:

    word: WordType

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

    def translate(self) -> str | list[str]:

        if isinstance(self.word, str):
            return translator.translate(self.word)
        return translator.translate_batch(self.word)

_abc = Dictionary("you can call me Sam")
print(_abc.translate())