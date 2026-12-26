
import streamlit as st

from services.llm_service import generate_response
from services.conversation_service import (
    build_messages,
    DEFAULT_SYSTEM_PROMPT
)


# Page configuration
st.set_page_config(
    page_title="ContextAI",
    page_icon="🤖",
    layout="centered"
)


# Application heading
st.title("🤖 ContextAI")
st.caption("Your AI-powered conversational assistant")


# Context configuration
MAX_HISTORY_MESSAGES = 10


# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar
with st.sidebar:
    st.title("ContextAI")
    st.write("An LLM-powered chatbot using Groq.")

    st.divider()

    st.subheader("Conversation Settings")

    st.write(
        f"Maximum history messages: {MAX_HISTORY_MESSAGES}"
    )

    st.write(
        f"Messages in conversation: "
        f"{len(st.session_state.messages)}"
    )

    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()


# Display conversation history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
user_input = st.chat_input("Ask me anything...")


if user_input:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                # Build optimized conversation context
                messages = build_messages(
                    conversation_history=st.session_state.messages,
                    system_prompt=DEFAULT_SYSTEM_PROMPT,
                    max_history_messages=MAX_HISTORY_MESSAGES
                )

                # Call Groq API
                response = generate_response(messages)

                st.markdown(response)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")
