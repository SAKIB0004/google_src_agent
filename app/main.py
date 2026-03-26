import streamlit as st

from app.agent.builder import build_agent
from app.config.settings import get_settings
from app.services.chat_service import stream_agent_response
from app.ui.components import (
    init_session_state,
    render_chat_history,
    render_header,
    render_sidebar,
    stream_assistant_reply,
)


@st.cache_resource
def get_agent():
    return build_agent()


def main():
    settings = get_settings()

    st.set_page_config(
        page_title=settings.APP_TITLE,
        page_icon=settings.PAGE_ICON,
        layout="centered",
    )

    init_session_state()
    render_sidebar()
    render_header()

    agent = get_agent()

    render_chat_history(st.session_state.history)

    query = st.chat_input("Type your question here...")

    if query:
        st.chat_message("user").markdown(query)
        st.session_state.history.append(
            {"role": "user", "content": query}
        )

        token_stream = stream_agent_response(
            agent=agent,
            user_query=query,
            thread_id=st.session_state.thread_id,
        )

        final_answer = stream_assistant_reply(token_stream)

        st.session_state.history.append(
            {"role": "assistant", "content": final_answer}
        )



if __name__ == "__main__":
    main()