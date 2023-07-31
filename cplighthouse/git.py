import os
import subprocess
from pathlib import Path
from urllib.parse import urlparse


class GitNotFoundError(OSError):
    def __init__(self):
        super().__init__("Git command not found. Please install Git.")


def is_git_url(url: str):
    # String verification
    if not isinstance(url, str):
        raise TypeError("The argument must be a string.")

    # Get the git suffix
    url = url.strip()
    url_lower = url.lower()
    url_split = url_lower.split(".")
    git_suffix = url_split[-1]

    if git_suffix == "git":
        # Check for SSH URL format
        if url.startswith("git@") and ":" in url:
            return True

        # parse the url
        parsed_url = urlparse(url)
        parsed_url_have_scheme = bool(parsed_url.scheme)
        parsed_url_have_netloc = bool(parsed_url.netloc)

        if parsed_url_have_netloc and parsed_url_have_scheme:
            return True

    return False


def sets_path(repo_url, base_path, clone_path):
    url_parts = str(repo_url).split("/")
    repo_folder_git = url_parts[-1]
    repo_name = repo_folder_git.split(".")[0]

    if not clone_path:
        result_path = (base_path / repo_name).resolve()
        result_path_str = str(result_path)

    elif Path(clone_path).is_absolute():
        result_path_str = clone_path

    else:
        result_path = (base_path / clone_path).resolve()
        result_path_str = str(result_path)

    result_path = Path(result_path_str)
    if result_path.exists() and os.listdir(result_path):
        raise FileExistsError(f"The repository already exists at: {result_path_str}")

    return result_path_str


def execute_git_clone(repo_url, clone_path):
    command = ["git", "clone", repo_url, clone_path]
    try:
        subprocess.run(command, capture_output=True, text=True, check=True)

    except FileNotFoundError as exc:
        if "No such file or directory: 'git'" in str(exc):
            raise GitNotFoundError() from exc

        raise exc


def git_clone(repo_url, clone_path="", base_path=""):
    base_path = Path(base_path)

    try:
        clone_path = sets_path(repo_url, base_path, clone_path)
        # Run the clone command
        execute_git_clone(repo_url, clone_path)
        return f"Repository cloned in: {clone_path}"

    except subprocess.CalledProcessError as e:
        raise subprocess.CalledProcessError(
            e.returncode, f"Error cloning the repository: {e.stderr}"
        ) from e
