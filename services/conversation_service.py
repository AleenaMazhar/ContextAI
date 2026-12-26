
DEFAULT_SYSTEM_PROMPT = """
You are ContextAI, a helpful and intelligent AI assistant.

Your responsibilities:
- Provide accurate and useful answers.
- Explain complex topics in simple language.
- Maintain context throughout the conversation.
- Give clear and structured responses.
"""


def build_messages(
    conversation_history,
    system_prompt=DEFAULT_SYSTEM_PROMPT
):
    """
    Build the messages list required by the LLM API.
    """

    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # Add conversation history
    messages.extend(conversation_history)

    return messages
