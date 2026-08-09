from services.groq_service import summarize_text


def generate_summary(context: str) -> str:
    """
    Create AI summary of project activity.
    """

    return summarize_text(context)