from pathlib import Path

from git import Repo, InvalidGitRepositoryError

from config import WORKSPACE_DIR


def get_repo() -> Repo:
    """
    Get Git repository from workspace.

    Returns:
        GitPython Repo object.

    Raises:
        ValueError:
            If workspace is not a git repository.
    """

    try:
        return Repo(
            WORKSPACE_DIR,
            search_parent_directories=True
        )

    except InvalidGitRepositoryError:
        raise ValueError(
            "Workspace is not a Git repository"
        )


def git_status() -> dict:
    """
    Return current git status.

    Returns:
        Repository status information.
    """

    repo = get_repo()

    changed_files = [
        item.a_path
        for item in repo.index.diff(None)
    ]

    return {
        "branch": repo.active_branch.name,
        "modified_files": changed_files,
        "has_changes": len(changed_files) > 0
    }


def current_branch() -> str:
    """
    Return current branch name.
    """

    repo = get_repo()

    return repo.active_branch.name


def recent_commits(limit: int = 5) -> list[dict]:
    """
    Return recent commits.

    Args:
        limit:
            Number of commits.

    Returns:
        Commit information.
    """

    repo = get_repo()

    commits = []

    for commit in repo.iter_commits(
        max_count=limit
    ):

        commits.append(
            {
                "hash": commit.hexsha[:7],
                "message": commit.message.strip(),
                "author": str(commit.author),
                "date": str(commit.committed_datetime)
            }
        )

    return commits