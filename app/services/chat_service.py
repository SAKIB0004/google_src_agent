from collections.abc import Generator

from app.utils.logger import get_logger

logger = get_logger(__name__)


def _extract_text_from_content(content) -> str:
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict):
                if item.get("type") == "text":
                    parts.append(item.get("text", ""))
        return "".join(parts)

    return ""


def stream_agent_response(agent, user_query: str, thread_id: str) -> Generator[str, None, None]:
    """
    Stream only assistant/model text.
    Skip tool messages and intermediate agent messages.
    """
    try:
        response = agent.stream(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": user_query,
                    }
                ]
            },
            {
                "configurable": {
                    "thread_id": thread_id
                }
            },
            stream_mode="messages",
        )

        for message_chunk, metadata in response:
            # important: only keep model output
            if metadata.get("langgraph_node") != "model":
                continue

            text = _extract_text_from_content(
                getattr(message_chunk, "content", "")
            )

            if text:
                yield text

    except Exception as exc:
        logger.exception("Streaming failed.")
        yield f"Sorry, something went wrong: {exc}"