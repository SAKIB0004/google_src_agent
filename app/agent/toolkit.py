from langchain.tools import tool
from langchain_community.utilities import GoogleSerperAPIWrapper

from app.config.settings import get_settings


@tool("google_search")
def google_search(query: str) -> str:
    """
    Search the web using Google Serper and return relevant search results.
    """
    settings = get_settings()
    search = GoogleSerperAPIWrapper(serper_api_key=settings.SERPER_API_KEY)
    return search.run(query)


def get_tools():
    return [google_search]