from smart_translate_background.app.core.typing import WordType

from abc import ABC, abstractmethod

class BaseTranslator(ABC):

    word: WordType

    @abstractmethod
    def __init__(self, word: WordType) -> None:
        self.word = word

    @abstractmethod
    def translate(self, text: WordType) -> str | list[str]: ...

class MyMemoryTranslator(BaseTranslator):

    word: WordType

    def __init__(self, word: WordType) -> None:
        self.word = word

    def translate(self, text: WordType) -> str | list[str]: ...