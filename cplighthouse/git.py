import shutil
import subprocess
from pathlib import Path


class GitNotFoundError(Exception):
    def __init__(self):
        super().__init__("Git command not found. Please install Git.")


def sets_path(repo_url, base_path, clone_path):
    url_parts = repo_url.split("/")
    repo_folder_git = url_parts[-1]
    repo_name = repo_folder_git.split(".")[0]

    if clone_path == "":
        result_path = base_path / repo_name
    else:
        result_path = base_path / clone_path

    result_path = result_path.resolve()

    if not result_path.is_relative_to(clone_path) and clone_path != "":
        raise ValueError("The clone path is outside the base directory.")

    if (result_path / repo_name).exists():
        raise FileExistsError(f"The repository already exists at: {clone_path}")

    return result_path


def execute_git_clone(repo_url, clone_path):
    if shutil.which("git") is None or not shutil.which("git").endswith("git"):
        raise GitNotFoundError()

    command = ["git", "clone", repo_url, str(clone_path)]
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    # Check if cloning was successful
    if result.returncode == 0:
        # Check for existence of .git subfolder
        verify_cloned_repo(clone_path)

        # Report the local path
        return f"Repository cloned in: {clone_path}"

    raise subprocess.CalledProcessError(
        result.returncode, "git clone", result.stdout, result.stderr
    )


def verify_cloned_repo(clone_path):
    git_folder = clone_path / ".git"
    if not git_folder.exists() or not git_folder.is_dir():
        raise subprocess.CalledProcessError(
            1, "git clone", "The .git subfolder was not found."
        )


def git_clone(repo_url, clone_path=""):
    # Get the name of the repository
    base_path = Path()
    try:
        # Verify that the custom cloning path was given
        # Check if destination directory already exists
        clone_path = sets_path(repo_url, base_path, clone_path)

        # Run the clone command
        result = execute_git_clone(repo_url, clone_path)
        print(result)

    except subprocess.CalledProcessError as e:
        raise subprocess.CalledProcessError(
            e.returncode, f"Error cloning the repository: {e.stderr}"
        ) from e
