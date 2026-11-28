from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv, find_dotenv

from smart_translate_background.app.core.types import SupportedLang

load_dotenv(find_dotenv(), override=True)


class config(BaseSettings):

    # app config
    HOST: str = Field(default="0.0.0.0", alias="HOST")
    PORT: int = Field(default=2011, alias="PORT")
    DEBUG: bool = Field(default=False, alias="DEBUG")

    # google stranslate configs
    SOURCE_LANGUAGE_CODE: SupportedLang = Field(
        default="en", alias="SOURCE_LANGUAGE_CODE"
    )
    TARGET_LANGUAGE_CODE: SupportedLang = Field(
        default="vi", alias="TARGET_LANGUAGE_CODE"
    )

    model_config = SettingsConfigDict(populate_by_name=True)


Config = config()
