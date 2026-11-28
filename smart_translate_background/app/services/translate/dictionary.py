from smart_translate_background.app.services.translate.translate import Translator


class Dictionary:

    word: str

    def __init__(self, word: str) -> None:

        if not isinstance(word, str):
            raise ValueError(f"Unknown word type: {type(word)}")

        if word.strip().lower():
            self.word = word.lower()
            return

        raise ValueError("Word cannot be empty")

    def __getitem__(self, item): ...

    def get_word_info(self, word: str): ...

    def translate(self) -> str:
        return Translator(self.word)
