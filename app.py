
import streamlit as st

from services.llm_service import generate_response
from services.conversation_service import (
    build_messages,
    DEFAULT_SYSTEM_PROMPT
)
from services.token_service import estimate_messages_tokens


st.set_page_config(
    page_title="ContextAI",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 ContextAI")
st.caption("Your AI-powered conversational assistant")

MAX_HISTORY_MESSAGES = 10
CONTEXT_BUDGET = 8000


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = DEFAULT_SYSTEM_PROMPT


# Build current context
current_context = build_messages(
    conversation_history=st.session_state.messages,
    system_prompt=st.session_state.system_prompt,
    max_history_messages=MAX_HISTORY_MESSAGES
)

estimated_tokens = estimate_messages_tokens(current_context)
usage_percentage = min(estimated_tokens / CONTEXT_BUDGET, 1.0)


# Sidebar
with st.sidebar:

    st.title("ContextAI")
    st.write("An LLM-powered chatbot using Groq.")

    st.divider()

    st.subheader("Conversation Settings")

    st.write(f"Maximum history messages: {MAX_HISTORY_MESSAGES}")
    st.write(f"Messages in conversation: {len(st.session_state.messages)}")

    st.divider()

    st.subheader("Customize System Prompt")

    st.text_area(
        "Tell ContextAI how to behave:",
        key="system_prompt",
        height=200,
        help="Define the chatbot's role, behavior, and response style."
    )

    if st.button("Reset to Default Prompt", use_container_width=True):
        st.session_state.system_prompt = DEFAULT_SYSTEM_PROMPT
        st.rerun()

    st.divider()

    st.subheader("Context Usage")

    st.metric(
        "Estimated tokens",
        f"{estimated_tokens:,}"
    )

    st.progress(usage_percentage)

    st.caption(
        f"Estimated app budget: {estimated_tokens:,} / "
        f"{CONTEXT_BUDGET:,} tokens"
    )

    st.caption("Token counts are approximate.")

    st.divider()

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# Display conversation history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
user_input = st.chat_input("Ask me anything...")


if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                messages = build_messages(
                    conversation_history=st.session_state.messages,
                    system_prompt=st.session_state.system_prompt,
                    max_history_messages=MAX_HISTORY_MESSAGES
                )

                response = generate_response(messages)

                st.markdown(response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")

    st.rerun()
