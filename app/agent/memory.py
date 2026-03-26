import uuid

from langgraph.checkpoint.memory import InMemorySaver


def get_checkpointer():
    return InMemorySaver()


def generate_thread_id() -> str:
    return str(uuid.uuid4())