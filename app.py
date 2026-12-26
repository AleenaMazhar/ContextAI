
import streamlit as st

from services.llm_service import generate_response
from services.conversation_service import (
    build_messages,
    DEFAULT_SYSTEM_PROMPT
)
from services.token_service import estimate_messages_tokens
from services.export_utils import export_as_txt, export_as_json


st.set_page_config(
    page_title="ContextAI",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 ContextAI")
st.caption("Your AI-powered conversational assistant")

MAX_HISTORY_MESSAGES = 10
CONTEXT_BUDGET = 8000


# Personality presets
PERSONALITY_PRESETS = {
    "General Assistant": DEFAULT_SYSTEM_PROMPT,

    "Python Tutor": """
    You are an expert Python programming tutor.
    Explain concepts step by step using simple language.
    Provide practical examples and code snippets.
    Help users understand programming fundamentals.
    """,

    "AI Engineer Mentor": """
    You are an experienced AI Engineer and technical mentor.
    Explain AI, machine learning, deep learning, and LLM concepts.
    Provide practical implementation guidance and industry insights.
    """,

    "Career Coach": """
    You are a professional technology career coach.
    Help users with job preparation, technical interviews,
    CV improvement, career planning, and professional development.
    """,

    "Concise Assistant": """
    You are a concise AI assistant.
    Give short, direct, and clear answers.
    Avoid unnecessary explanations unless requested.
    """
}


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = DEFAULT_SYSTEM_PROMPT

if "personality" not in st.session_state:
    st.session_state.personality = "General Assistant"

if "temperature" not in st.session_state:
    st.session_state.temperature = 0.7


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

    # Personality selection
    st.subheader("Chatbot Personality")

    selected_personality = st.selectbox(
        "Choose a personality:",
        options=list(PERSONALITY_PRESETS.keys()),
        key="personality"
    )

    if st.button("Apply Personality", use_container_width=True):
        st.session_state.system_prompt = PERSONALITY_PRESETS[
            selected_personality
        ]
        st.rerun()

    st.divider()

    # Custom system prompt
    st.subheader("Customize System Prompt")

    st.text_area(
        "Tell ContextAI how to behave:",
        key="system_prompt",
        height=180
    )

    if st.button("Reset to Default Prompt", use_container_width=True):
        st.session_state.system_prompt = DEFAULT_SYSTEM_PROMPT
        st.session_state.personality = "General Assistant"
        st.rerun()

    st.divider()

    # Temperature control
    st.subheader("Response Creativity")

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=2.0,
        value=st.session_state.temperature,
        step=0.1,
        key="temperature"
    )

    st.caption(
        "Lower values produce more consistent responses. "
        "Higher values allow more variation."
    )

    st.divider()

    # Context usage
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

    # Conversation export
    st.subheader("Export Conversation")

    if st.session_state.messages:

        txt_data = export_as_txt(st.session_state.messages)
        json_data = export_as_json(st.session_state.messages)

        st.download_button(
            label="📄 Download as TXT",
            data=txt_data,
            file_name="contextai_conversation.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.download_button(
            label="📦 Download as JSON",
            data=json_data,
            file_name="contextai_conversation.json",
            mime="application/json",
            use_container_width=True
        )

    else:
        st.caption("Start a conversation to enable exports.")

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

                response = generate_response(
                    messages,
                    temperature=st.session_state.temperature
                )

                st.markdown(response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")

    st.rerun()
