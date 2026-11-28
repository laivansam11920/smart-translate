from deep_translator import GoogleTranslator, MyMemoryTranslator

from smart_translate_background.app.core.config import Config

My_Memory_Translator = MyMemoryTranslator(source="en-US", target="vi-VN")
Google_Translator = GoogleTranslator(
    source=Config.SOURCE_LANGUAGE_CODE, target=Config.TARGET_LANGUAGE_CODE
)
