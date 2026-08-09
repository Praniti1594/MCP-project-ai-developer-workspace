from fastmcp import FastMCP

from tools.git_tools import (
    get_git_status,
    get_current_branch,
    get_recent_commits,
)

from services.project_service import (
    summarize_project_activity,
)

from tools.filesystem_tools import (
    list_project_files,
    get_file_content,
    search_in_files,
    create_project_file,
    update_project_file,
    delete_project_file
)

mcp = FastMCP(
    "Mini DevPilot"
)


@mcp.tool()
def project_files() -> list[str]:
    """
    List all files in the workspace.
    """

    return list_project_files()


@mcp.tool()
def read_file(path: str) -> str:
    """
    Read a file from the workspace.
    """

    return get_file_content(path)


@mcp.tool()
def search_files(keyword: str) -> list[str]:
    """
    Search text inside project files.
    """

    return search_in_files(keyword)

@mcp.tool()
def git_status() -> dict:
    """
    Show current Git status.
    """

    return get_git_status()


@mcp.tool()
def current_branch() -> str:
    """
    Show current Git branch.
    """

    return get_current_branch()


@mcp.tool()
def recent_commits(
    limit: int = 5
) -> list[dict]:
    """
    Show recent Git commits.
    """

    return get_recent_commits(limit)

@mcp.tool()
def summarize_work(
    limit: int = 5
) -> str:
    """
    Summarize recent project development activity.
    """

    return summarize_project_activity(limit)


@mcp.tool()
def create_file(
    path: str,
    content: str
) -> str:
    """
    Create a new project file.
    """

    return create_project_file(
        path,
        content
    )



@mcp.tool()
def update_file(
    path: str,
    content: str
) -> str:
    """
    Update a project file.
    """

    return update_project_file(
        path,
        content
    )



@mcp.tool()
def delete_file(
    path: str
) -> str:
    """
    Delete a project file.
    """

    return delete_project_file(
        path
    )


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000
    )

