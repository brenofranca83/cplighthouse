import subprocess
from pathlib import Path
from urllib.parse import urlparse

# Clone_path sempre será uma string
# lógica do git_clone está falha, clonar localmente n consegue ter um clone_path genérico


class GitNotFoundError(OSError):
    def __init__(self):
        super().__init__("Git command not found. Please install Git.")


class LinkFormattingError(Exception):
    def __init__(self):
        super().__init__("The provided link is not properly formatted as expected.")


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

    if Path(result_path_str).exists():
        raise FileExistsError(f"The repository already exists at: {result_path_str}")

    return result_path_str


def execute_git_clone(repo_url, clone_path):
    command = ["git", "clone", repo_url, clone_path]
    try:
        result = subprocess.run(command, capture_output=True, text=True, check=True)
        # Check if cloning was successful
        if result.returncode == 0:
            # Check for existence of .git subfolder
            verify_cloned_repo(clone_path)

            # Report the local path
            return f"Repository cloned in: {clone_path}"

    except FileNotFoundError as exc:
        error_message = str(exc)

        if error_message == "[Errno 2] No such file or directory: 'git'":
            raise GitNotFoundError() from exc

    raise subprocess.CalledProcessError(
        result.returncode, "git clone", result.stdout, result.stderr
    )


def verify_cloned_repo(clone_path):
    git_folder = Path(clone_path + "/" + ".git")
    if not git_folder.exists() or not git_folder.is_dir():
        raise subprocess.CalledProcessError(
            1, "git clone", "The .git subfolder was not found."
        )


def git_clone(repo_url, clone_path="", base_path=""):
    base_path = Path(base_path)

    try:
        clone_path = sets_path(repo_url, base_path, clone_path)
        # Run the clone command
        result = execute_git_clone(repo_url, clone_path)
        return result

    except subprocess.CalledProcessError as e:
        raise subprocess.CalledProcessError(
            e.returncode, f"Error cloning the repository: {e.stderr}"
        ) from e
