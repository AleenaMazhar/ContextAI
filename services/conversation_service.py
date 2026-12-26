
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
    system_prompt=DEFAULT_SYSTEM_PROMPT,
    max_history_messages=10
):
    """
    Build LLM messages while managing conversation context.

    The system prompt is always preserved.
    Only recent conversation messages are included.
    """

    if max_history_messages < 0:
        raise ValueError("Maximum history messages cannot be negative.")


    valid_history = [
        {
            "role": message["role"],
            "content": message["content"]
        }
        for message in conversation_history
        if message.get("role") in ("user", "assistant")
        and isinstance(message.get("content"), str)
        and message["content"].strip()
    ]

    # Select recent messages
    if max_history_messages == 0:
        recent_messages = []
    else:
        recent_messages = valid_history[-max_history_messages:]

        # Avoid starting with an orphaned assistant message
        if recent_messages and recent_messages[0]["role"] == "assistant":
            recent_messages = recent_messages[1:]

    # Always preserve the system prompt
    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    messages.extend(recent_messages)

    return messages
