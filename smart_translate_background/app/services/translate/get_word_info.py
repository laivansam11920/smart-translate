from typing import Any
import requests


class GetWordInfo:

    word: str | list[str]

    def __init__(self, word: str | list[str]) -> None:
        self.word = word

    @staticmethod
    def _normalize_audio_url(url: str) -> str:
        if not url.strip():
            return ""
        return f"https:{url}" if url.startswith("//") else url
