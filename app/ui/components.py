import streamlit as st

from app.agent.memory import generate_thread_id
from app.config.settings import get_settings


def init_session_state():
    if "history" not in st.session_state:
        st.session_state.history = []

    if "thread_id" not in st.session_state:
        st.session_state.thread_id = generate_thread_id()


def render_header():
    settings = get_settings()
    st.subheader(settings.APP_TITLE)
    st.write(settings.APP_DESCRIPTION)


def render_sidebar():
    with st.sidebar:
        st.title("QuickAnswer")
        st.caption("Web Search + Memory + Streaming")

        if "thread_id" in st.session_state:
            st.caption(f"Thread ID: {st.session_state.thread_id[:8]}...")

        if st.button("Start New Chat", use_container_width=True):
            st.session_state.history = []
            st.session_state.thread_id = generate_thread_id()
            st.rerun()


def render_chat_history(history: list[dict]):
    for message in history:
        st.chat_message(message["role"]).markdown(message["content"])


def stream_assistant_reply(token_stream) -> str:
    full_message = ""

    with st.chat_message("assistant"):
        placeholder = st.empty()

        for token in token_stream:
            full_message += token
            placeholder.markdown(full_message)

    return full_message