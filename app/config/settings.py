from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict
from dotenv import load_dotenv
load_dotenv()


class Settings(BaseSettings):
    GROQ_API_KEY: str
    SERPER_API_KEY: str

    MODEL_NAME: str = "openai/gpt-oss-20b"
    APP_TITLE: str = "QuickAnswer - Q&A Bot with Google Serper API"
    APP_DESCRIPTION: str = (
        "Ask any question and the bot will use Google Serper to search the web."
    )
    PAGE_ICON: str = "🔎"
    DEBUG: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()