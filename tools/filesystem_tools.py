from services.filesystem_service import (
    list_files,
    read_file,
    search_files,
)
from services.filesystem_service import (
    create_file,
    update_file,
    delete_file
)

def list_project_files() -> list[str]:
    """
    List project files.
    """

    return list_files()


def get_file_content(path: str) -> str:
    """
    Read a project file.
    """

    return read_file(path)


def search_in_files(keyword: str) -> list[str]:
    """
    Search keyword in project.
    """

    return search_files(keyword)


def create_project_file(
    path: str,
    content: str
) -> str:
    """
    Create a new file in the workspace.
    """

    return create_file(
        path,
        content
    )




def update_project_file(
    path: str,
    content: str
) -> str:
    """
    Update an existing file.
    """

    return update_file(
        path,
        content
    )




def delete_project_file(
    path: str
) -> str:
    """
    Delete a file from the workspace.
    """

    return delete_file(
        path
    )