
import streamlit as st
from datetime import datetime

from services.llm_service import generate_response
from services.conversation_service import (
    build_messages,
    DEFAULT_SYSTEM_PROMPT
)
from services.token_service import estimate_messages_tokens
from services.export_utils import export_as_txt, export_as_json


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="ContextAI - AI Chatbot",
    page_icon="🤖",
    layout="wide"
)


# --------------------------------------------------
# Custom Styling
# --------------------------------------------------

st.markdown("""
<style>
    .main-title {
        font-size: 36px;
        font-weight: 700;
        margin-bottom: 0;
    }

    .subtitle {
        color: #888888;
        font-size: 15px;
        margin-bottom: 25px;
    }

    .welcome-box {
        padding: 35px;
        border-radius: 15px;
        background-color: rgba(128, 128, 128, 0.08);
        text-align: center;
        margin-top: 30px;
        margin-bottom: 25px;
    }

    .welcome-box h2 {
        margin-bottom: 10px;
    }

    .suggestion {
        padding: 12px;
        border-radius: 10px;
        border: 1px solid rgba(128, 128, 128, 0.3);
        text-align: center;
    }

    section[data-testid="stSidebar"] {
        border-right: 1px solid rgba(128, 128, 128, 0.2);
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# Application Configuration
# --------------------------------------------------

MAX_HISTORY_MESSAGES = 10
CONTEXT_BUDGET = 8000

PERSONALITY_PRESETS = {
    "General Assistant": DEFAULT_SYSTEM_PROMPT,

    "Python Tutor": """
    You are an expert Python programming tutor.
    Explain concepts step by step using simple language.
    Provide practical examples and code snippets.
    """,

    "AI Engineer Mentor": """
    You are an experienced AI Engineer and technical mentor.
    Explain AI, machine learning, deep learning, and LLM concepts.
    Provide practical implementation guidance.
    """,

    "Career Coach": """
    You are a professional technology career coach.
    Help users with job preparation, technical interviews,
    CV improvement, and career planning.
    """,

    "Concise Assistant": """
    You are a concise AI assistant.
    Give short, direct, and clear answers.
    Avoid unnecessary explanations unless requested.
    """
}


# --------------------------------------------------
# Session State
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = DEFAULT_SYSTEM_PROMPT

if "personality" not in st.session_state:
    st.session_state.personality = "General Assistant"

if "temperature" not in st.session_state:
    st.session_state.temperature = 0.7


# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:

    st.title("🤖 ContextAI")
    st.caption("Your AI-powered conversational assistant")

    st.divider()

    st.subheader("Conversation")

    st.metric(
        "Total messages",
        len(st.session_state.messages)
    )

    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.subheader("Chatbot Personality")

    selected_personality = st.selectbox(
        "Choose personality",
        options=list(PERSONALITY_PRESETS.keys()),
        key="personality"
    )

    if st.button(
        "Apply Personality",
        use_container_width=True
    ):
        st.session_state.system_prompt = PERSONALITY_PRESETS[
            selected_personality
        ]
        st.rerun()

    st.text_area(
        "Customize System Prompt",
        key="system_prompt",
        height=150
    )

    if st.button(
        "Reset Default Prompt",
        use_container_width=True
    ):
        st.session_state.system_prompt = DEFAULT_SYSTEM_PROMPT
        st.session_state.personality = "General Assistant"
        st.rerun()

    st.divider()

    st.subheader("Response Settings")

    st.slider(
        "Temperature",
        min_value=0.0,
        max_value=2.0,
        step=0.1,
        key="temperature"
    )

    st.divider()

    st.subheader("Context Usage")

    current_context = build_messages(
        conversation_history=st.session_state.messages,
        system_prompt=st.session_state.system_prompt,
        max_history_messages=MAX_HISTORY_MESSAGES
    )

    estimated_tokens = estimate_messages_tokens(current_context)

    st.metric(
        "Estimated tokens",
        f"{estimated_tokens:,}"
    )

    st.progress(
        min(estimated_tokens / CONTEXT_BUDGET, 1.0)
    )

    st.caption(
        f"Estimated app budget: {estimated_tokens:,} / "
        f"{CONTEXT_BUDGET:,}"
    )

    st.caption("Token counts are approximate.")

    st.divider()

    st.subheader("Export Conversation")

    if st.session_state.messages:

        st.download_button(
            "📄 Download TXT",
            data=export_as_txt(st.session_state.messages),
            file_name="contextai_conversation.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.download_button(
            "📦 Download JSON",
            data=export_as_json(st.session_state.messages),
            file_name="contextai_conversation.json",
            mime="application/json",
            use_container_width=True
        )

    else:
        st.caption("No conversation available to export.")


# --------------------------------------------------
# Main Chat Interface
# --------------------------------------------------

st.markdown(
    '<p class="main-title">ContextAI</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Your intelligent AI-powered conversational assistant</p>',
    unsafe_allow_html=True
)


# --------------------------------------------------
# Welcome Screen
# --------------------------------------------------

if not st.session_state.messages:

    st.markdown("""
    <div class="welcome-box">
        <h2>👋 Welcome to ContextAI!</h2>
        <p>Ask questions, explore ideas, write code, or learn something new.</p>
        <p>I'm here to help you.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Try asking something")

    suggestions = [
        "Explain artificial intelligence in simple words.",
        "Give me a Python programming challenge.",
        "What is Retrieval-Augmented Generation?",
        "How can I prepare for an AI Engineer interview?"
    ]

    columns = st.columns(2)

    for index, suggestion in enumerate(suggestions):

        with columns[index % 2]:

            if st.button(
                suggestion,
                use_container_width=True,
                key=f"suggestion_{index}"
            ):
                st.session_state.pending_prompt = suggestion
                st.rerun()


# --------------------------------------------------
# Display Chat History
# --------------------------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("timestamp"):
            st.caption(message["timestamp"])


# --------------------------------------------------
# Handle User Input
# --------------------------------------------------

user_input = st.chat_input("Message ContextAI...")

if "pending_prompt" in st.session_state:
    user_input = st.session_state.pop("pending_prompt")


if user_input:

    timestamp = datetime.now().strftime("%d %b %Y, %I:%M %p")

    user_message = {
        "role": "user",
        "content": user_input,
        "timestamp": timestamp
    }

    st.session_state.messages.append(user_message)

    with st.chat_message("user"):
        st.markdown(user_input)
        st.caption(timestamp)

    with st.chat_message("assistant"):

        with st.spinner("ContextAI is thinking..."):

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

                assistant_timestamp = datetime.now().strftime(
                    "%d %b %Y, %I:%M %p"
                )

                st.caption(assistant_timestamp)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response,
                    "timestamp": assistant_timestamp
                })

            except Exception as e:

                st.error(
                    f"Unable to generate a response. {e}"
                )
                