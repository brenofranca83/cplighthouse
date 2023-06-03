import subprocess
from pathlib import Path


def verify_path(repo_url, base_path, clone_path):
    if clone_path == "":
        repo_name = repo_url.split("/")[-1].split(".")[0]
        result_path = base_path / repo_name
    else:
        result_path = base_path / clone_path

    return result_path


def execute_command(repo_url, clone_path):
    command = ["git", "clone", repo_url, str(clone_path)]
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    return result


def verify_cloned_repo(clone_path):
    git_folder = clone_path / ".git"
    if not git_folder.exists() or not git_folder.is_dir():
        raise subprocess.CalledProcessError(
            1, "git clone", "A subpasta .git não foi encontrada."
        )


def verify_existing_directory(clone_path):
    if clone_path.exists():
        raise FileExistsError(f"O repositório já existe em: {clone_path}")


def git_clone(repo_url, clone_path=""):
    # Get the name of the repository
    base_path = Path()
    # Verify that the custom cloning path was given
    clone_path = verify_path(repo_url, base_path, clone_path)

    try:
        # Check if destination directory already exists
        verify_existing_directory(clone_path)

        # Run the clone command
        result = execute_command(repo_url, clone_path)

        # Check if cloning was successful
        if result.returncode == 0:
            # Check for existence of .git subfolder
            verify_existing_directory(clone_path)

            # Report the local path
            print(f"Repositório clonado em: {clone_path}")
        else:
            raise subprocess.CalledProcessError(
                result.returncode, "git clone", result.stdout, result.stderr
            )

    except subprocess.CalledProcessError as e:
        raise subprocess.CalledProcessError(
            e.returncode, f"Erro ao clonar o repositório: {e.stderr}"
        ) from e
