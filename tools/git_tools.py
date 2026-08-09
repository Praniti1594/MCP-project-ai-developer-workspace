from services.git_service import (
    git_status,
    current_branch,
    recent_commits,
)


def get_git_status() -> dict:
    """
    Get current git status.
    """

    return git_status()


def get_current_branch() -> str:
    """
    Get current branch.
    """

    return current_branch()


def get_recent_commits(
    limit: int = 5
) -> list[dict]:
    """
    Get recent commits.
    """

    return recent_commits(limit)