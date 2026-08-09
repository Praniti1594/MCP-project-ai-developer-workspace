from pathlib import Path


from config import WORKSPACE_DIR


IGNORE_DIRS = {
    ".git",
    "__pycache__",
    ".venv",
    "node_modules",
}


def list_files() -> list[str]:
    """
    Return all project files inside the workspace.
    """

    files = []

    for path in WORKSPACE_DIR.rglob("*"):

        if not path.is_file():
            continue

        relative = path.relative_to(WORKSPACE_DIR)

        if any(part in IGNORE_DIRS for part in relative.parts):
            continue

        files.append(str(relative))

    return sorted(files)


def read_file(path: str) -> str:
    """
    Read a file from the workspace.

    Args:
        path:
            Relative file path.

    Returns:
        File content.
    """

    file_path = WORKSPACE_DIR / path

    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {path}"
        )

    if not file_path.is_file():
        raise ValueError(
            "Path is not a file"
        )

    return file_path.read_text(
        encoding="utf-8"
    )


def search_files(keyword: str) -> list[str]:
    """
    Search keyword inside project files.
    """

    results = []

    for file in WORKSPACE_DIR.rglob("*"):

        if not file.is_file():
            continue

        relative = file.relative_to(WORKSPACE_DIR)

        if any(part in IGNORE_DIRS for part in relative.parts):
            continue

        try:

            content = file.read_text(
                encoding="utf-8"
            )

            if keyword.lower() in content.lower():
                results.append(str(relative))

        except UnicodeDecodeError:
            continue

    return sorted(results)

def create_file(path: str, content: str) -> str:
    """
    Create a new file inside workspace.
    """

    file_path = WORKSPACE_DIR / path

    if file_path.exists():
        raise FileExistsError(
            f"File already exists: {path}"
        )

    file_path.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    file_path.write_text(
        content,
        encoding="utf-8"
    )

    return f"Created file: {path}"



def update_file(path: str, content: str) -> str:
    """
    Update existing file.
    """

    file_path = WORKSPACE_DIR / path

    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {path}"
        )

    file_path.write_text(
        content,
        encoding="utf-8"
    )

    return f"Updated file: {path}"



def delete_file(path: str) -> str:
    """
    Delete a file from workspace.
    """

    file_path = WORKSPACE_DIR / path


    if not file_path.exists():
        raise FileNotFoundError(
            f"File not found: {path}"
        )


    if not file_path.is_file():
        raise ValueError(
            "Path is not a file"
        )


    file_path.unlink()


    return f"Deleted file: {path}"