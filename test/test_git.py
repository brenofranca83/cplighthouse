import os
import zipfile
from pathlib import Path

import pytest

from cplighthouse.git import GitNotFoundError, execute_git_clone, sets_path


def extract_zip(zip_path, extract_dir):
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(extract_dir)


def test_empty_clone_path(tmp_path: Path):
    # Given
    repo_url = "https://gitlab.com/unicamp_laser/cplighthouse.git"
    clone_path = ""
    expected = (tmp_path / "cplighthouse").resolve()

    # When
    result = sets_path(repo_url, tmp_path, clone_path)

    # Then
    assert result == expected


def test_specific_clone_path(tmp_path: Path):
    # Given
    repo_url = "https://gitlab.com/unicamp_laser/cplighthouse.git"
    clone_path = tmp_path
    expected = tmp_path

    # When
    result = sets_path(repo_url, tmp_path, clone_path)

    # Then
    assert result == expected


def test_error_clone_path_outside_base_directory(tmp_path: Path):
    # Given
    repo_url = "https://gitlab.com/unicamp_laser/cplighthouse.git"
    clone_path = Path(".")
    expected = "The clone path is outside the base directory."

    # When
    with pytest.raises(ValueError) as error:
        sets_path(repo_url, tmp_path, clone_path)
    result = str(error.value)

    # Then
    assert result == expected


# def test_path_does_not_exist(tmp_path: Path):


def test_existing_repository(tmp_path: Path):
    # Given
    clone_path = tmp_path / "cplighthouse"
    clone_path.mkdir()
    expected = f"The repository already exists at: {clone_path}"

    # When
    with pytest.raises(FileExistsError) as error:
        sets_path("", tmp_path, clone_path)
    result = str(error.value)

    # Then
    assert result == expected


def test_git_error(tmp_path: Path):
    # Given
    repo_name = "hello-world"
    clone_path = tmp_path / repo_name
    clone_path.mkdir()
    repo_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    expected = "Git command not found. Please install Git."
    original_path = os.environ["PATH"]

    # Define the new PATH
    os.environ["PATH"] = str(tmp_path)

    # When
    with pytest.raises(GitNotFoundError) as error:
        execute_git_clone(repo_url, clone_path)
    result = str(error.value)

    # Restore the original PATH
    os.environ["PATH"] = original_path

    # Then
    assert result == expected


def test_execute_clone_returns_clone_path(tmp_path: Path):
    # Given
    repo_name = "hello-world"
    clone_path = tmp_path / repo_name
    clone_path.mkdir()
    repo_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    expected = f"Repository cloned in: {clone_path}"

    # When
    result = execute_git_clone(repo_url, clone_path)

    # Then
    assert result == expected


def test_local_clone(tmp_path: Path):
    # Given
    zip_path = tmp_path / "Repository"
    zip_path.mkdir()
    extract_zip(Path("test/hello-world.zip"), zip_path)
    clone_path = tmp_path / "Documents"
    clone_path.mkdir()
    repo_path = zip_path / "hello-world"
    expected = f"Repository cloned in: {clone_path}"

    # When
    result = execute_git_clone(repo_path, clone_path)

    # Then
    assert expected == result


def test_https_clone(tmp_path: Path):
    # Given
    clone_path = tmp_path / "Documents"
    clone_path.mkdir()
    repo_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    expected = f"Repository cloned in: {clone_path}"

    # When
    result = execute_git_clone(repo_url, clone_path)

    # Then
    assert expected == result


def test_ssh_clone(tmp_path: Path):
    # Given
    repo_url = "git@gitlab.com:Pedro_afb/hello-world.git"
    clone_path = ""
    clone_path = sets_path(repo_url, tmp_path, clone_path)
    expected = f"Repository cloned in: {clone_path}"

    # When
    result = execute_git_clone(repo_url, clone_path)

    # Then
    assert result == expected
