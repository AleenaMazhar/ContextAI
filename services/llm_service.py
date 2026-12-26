
from groq import Groq, APIError, APIConnectionError, RateLimitError
from config import GROQ_API_KEY, GROQ_MODEL

client = Groq(api_key=GROQ_API_KEY)


def generate_response(messages, temperature=0.7):
    """
    Generate an AI response using Groq.
    """

    if not messages:
        raise ValueError("Messages cannot be empty.")

    if not 0 <= temperature <= 2:
        raise ValueError("Temperature must be between 0 and 2.")

    try:
        response = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            temperature=temperature,
            max_completion_tokens=1024
        )

        content = response.choices[0].message.content

        if not content:
            raise ValueError("The model returned an empty response.")

        return content

    except RateLimitError as e:
        raise RuntimeError(
            "Groq API rate limit exceeded. Please try again later."
        ) from e

    except APIConnectionError as e:
        raise RuntimeError(
            "Unable to connect to Groq. Check your internet connection."
        ) from e

    except APIError as e:
        raise RuntimeError(
            f"Groq API error: {e}"
        ) from e
