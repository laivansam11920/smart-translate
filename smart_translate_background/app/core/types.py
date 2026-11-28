from collections.abc import Iterable
from typing import Literal

type WordType = str | Iterable[str]
type SupportedLang = Literal["en", "vi", "ja", "ko"]
