from groq import Groq

from config import (
    GROQ_API_KEY,
    GROQ_MODEL,
)


def summarize_text(context: str) -> str:
    """
    Generate a summary using Groq.

    Args:
        context:
            Project information.

    Returns:
        AI generated summary.
    """

    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY is missing"
        )

    client = Groq(
        api_key=GROQ_API_KEY
    )

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a senior software "
                    "engineering assistant. "
                    "Summarize development work."
                )
            },
            {
                "role": "user",
                "content": context
            }
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content