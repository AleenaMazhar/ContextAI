
from groq import Groq
from config import GROQ_API_KEY, GROQ_MODEL


# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)


def generate_response(messages, temperature=0.7):
    """
    Generate a response using the Groq LLM API.

    Args:
        messages: List of conversation messages.
        temperature: Controls response randomness.

    Returns:
        Generated assistant response.
    """

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=messages,
        temperature=temperature,
        max_completion_tokens=1024
    )

    return response.choices[0].message.content
