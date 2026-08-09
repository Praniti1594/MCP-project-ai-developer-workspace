from services.git_service import recent_commits
from services.filesystem_service import read_file
from services.groq_service import summarize_text


def summarize_project_activity(
    limit: int = 5
) -> str:
    """
    Summarize recent project activity.

    Workflow:
    1. Get commits
    2. Read README
    3. Ask Groq
    """

    commits = recent_commits(limit)

    try:
        readme = read_file(
            "README.md"
        )

    except Exception:
        readme = "No README found."

    context = f"""
Project README:

{readme}


Recent Git commits:

{commits}
"""

    return summarize_text(context)