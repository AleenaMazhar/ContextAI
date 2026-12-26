
import streamlit as st

st.set_page_config(
    page_title="ContextAI",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 ContextAI")
st.caption("Your AI-powered conversational assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.title("ContextAI")
    st.write("An LLM-powered chatbot using Groq.")

    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

st.info("Welcome! Start a conversation below.")
