from langchain_groq import ChatGroq

from app.config.settings import get_settings


def get_llm() -> ChatGroq:
    settings = get_settings()

    return ChatGroq(
        model=settings.MODEL_NAME,
        temperature=0,
        streaming=True,
    )