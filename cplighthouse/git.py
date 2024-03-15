import os
import subprocess
from pathlib import Path
from urllib.parse import urlparse


class GitNotFoundError(OSError):
    def __init__(self):
        super().__init__("Git command not found. Please install Git.")


class RepositoryNotFoundError(FileNotFoundError):
    def __init__(self, repository_name):
        super().__init__(f"repository '{repository_name}' does not exist")


class FolderNotEmptyError(FileExistsError):
    def __init__(self, clone_path):
        super().__init__(f"Clone path is not empty at: {clone_path}")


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
    if isinstance(repo_url, list):
        result_path_str_list = []
        for url in repo_url:
            result_path_str = sets_path(url, base_path, clone_path)
            result_path_str_list.append(result_path_str)
        return result_path_str_list

    repo_name = extract_repo_name_from_url(repo_url)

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
        raise FolderNotEmptyError(result_path_str)

    return result_path_str


def extract_repo_name_from_url(repo_url):
    url_parts = repo_url.split("/")
    repo_folder_git = url_parts[-1]
    repo_name = repo_folder_git.split(".")[0]
    return repo_name


def execute_git_clone(repo_url, clone_path):
    if isinstance(repo_url, list):
        for url, path in zip(repo_url, clone_path):
            execute_git_clone(url, path)
    else:
        command = ["git", "clone", repo_url, clone_path]
        try:
            subprocess.run(command, capture_output=True, text=True, check=True)

        except FileNotFoundError as exc:
            exc_str = str(exc)
            if "No such file or directory: 'git'" in exc_str:
                raise GitNotFoundError() from exc
            raise exc

        except subprocess.CalledProcessError as exc:
            if f"repository '{repo_url}'" in exc.stderr:
                raise RepositoryNotFoundError(repo_url) from exc

            raise exc


def git_clone(repo_url: str, clone_path="", base_path=""):
    base_path = Path(base_path)
    clone_path = sets_path(repo_url, base_path, clone_path)
    execute_git_clone(repo_url, clone_path)
    if isinstance(clone_path, list):
        return f"Repositories cloned in: {', '.join(clone_path)}"
    return f"Repository cloned in: {clone_path}"
