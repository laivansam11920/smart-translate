from smart_translate_background.app.extensions.google_translate import (
    My_Memory_Translator,
)
from deep_translator import GoogleTranslator, MyMemoryTranslator

from abc import ABC, abstractmethod
from typing import Any

__all__ = ["Translator"]


class BaseTranslator(ABC):

    word: str | list[str]
    translator: Any

    @abstractmethod
    def __init__(self, word: str | list[str]) -> None:
        self.word = word

    @abstractmethod
    def translate(self) -> str | list[str]: ...


class MemoryTranslator(BaseTranslator):

    word: str | list[str]
    translator: MyMemoryTranslator

    def __init__(self, word: str | list[str]) -> None:
        self.word = word
        self.translator = My_Memory_Translator

    def translate(self) -> str | list[str]:
        if isinstance(self.word, str):
            return self.translator.translate(self.word)
        return self.translator.translate_batch(self.word)


class Translator:
    def __new__(cls, word: str | list[str]) -> str | list[str]:
        translator: BaseTranslator = MemoryTranslator(word)
        return translator.translate()
