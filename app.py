
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="ContextAI",
    page_icon="🤖",
    layout="centered"
)

# Application title
st.title("🤖 ContextAI")

st.caption("Your AI-powered conversational assistant")

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.title("ContextAI")
    st.write("An LLM-powered chatbot using Groq.")

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask me anything...")

if user_input:
    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                from services.llm_service import generate_response

                response = generate_response(
                    st.session_state.messages
                )

                st.markdown(response)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")
