import tiktoken

try:
    ENCODING = tiktoken.get_encoding("cl100k_base")
except Exception:
    ENCODING = None


def estimate_tokens(text):
    """Estimate the number of tokens in text."""

    if not text:
        return 0

    if ENCODING:
        return len(ENCODING.encode(text))

    return max(1, len(text) // 4)


def estimate_messages_tokens(messages):
    """Estimate tokens used by conversation messages."""

    total_tokens = 0

    for message in messages:
        total_tokens += estimate_tokens(message.get("role", ""))
        total_tokens += estimate_tokens(message.get("content", ""))
        total_tokens += 4

    return total_tokens
