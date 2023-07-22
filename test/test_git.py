import os
import subprocess
from pathlib import Path

import pytest

from cplighthouse.git import GitNotFoundError, git_clone, is_git_url


@pytest.fixture
def patched_path(tmp_path: Path):
    original_path = os.environ["PATH"]
    path = str(tmp_path)
    os.environ["PATH"] = path
    yield path
    os.environ["PATH"] = original_path


def test_https_url_git():
    # Given
    string = "https://gitlab.com/unicamp_laser/cplighthouse.git"
    expected = True

    # When
    result = is_git_url(string)

    # Then
    assert result == expected


def test_not_url_git():
    # Given
    string = "Hello"
    expected = False

    # When
    result = is_git_url(string)

    # Then
    assert result == expected


def test_error_git_url():
    # Given
    argument = 1
    expected = "The argument must be a string."

    # When
    with pytest.raises(TypeError) as error:
        is_git_url(argument)
    result = str(error.value)

    # Then
    assert result == expected


def test_ssh_url_git():
    # Given
    string = "git@gitlab.com:unicamp_laser/cplighthouse.git"
    expected = True

    # When
    result = is_git_url(string)

    # Then
    assert result == expected


def test_https_url_git_with_only_scheme():
    # Given
    string = "https://"
    expected = False

    # When
    result = is_git_url(string)

    # Then
    assert result == expected


def test_https_url_git_with_only_netloc():
    # Given
    string = "gitlab.com/unicamp_laser/cplighthouse.git"
    expected = False

    # When
    result = is_git_url(string)

    # Then
    assert result == expected


def test_existing_repository(tmp_path: Path):
    # Given
    existent_absolute_base_path = tmp_path / "existent/path"
    existent_absolute_base_path.mkdir(parents=True)
    (existent_absolute_base_path / "folder").mkdir(parents=True)
    expected = f"The repository already exists at: {existent_absolute_base_path}"

    # When
    with pytest.raises(FileExistsError) as error:
        git_clone("", existent_absolute_base_path, tmp_path)
    result = str(error.value)

    # Then
    assert result == expected


def test_git_error(tmp_path: Path, patched_path: str):
    # Given
    clone_path = str(tmp_path / "hello-world")
    repo_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    expected = "Git command not found. Please install Git."

    # When
    with pytest.raises(GitNotFoundError) as error:
        git_clone(repo_url, clone_path)
    result = str(error.value)

    # Then
    assert result == expected


def test_local_clone_with_absolute_clone_path(
    tmp_path: Path, git_local_repository: Path
):
    # Given
    folder_path = tmp_path / "Documents"
    clone_path = str(folder_path)
    expected = f"Repository cloned in: {clone_path}"

    # When
    result = git_clone(git_local_repository, clone_path, tmp_path)

    # Then
    assert expected == result


def test_local_clone_with_empty_clone_path(tmp_path: Path, git_local_repository: Path):
    # Given
    repo_name = "hello-world"
    clone_path = ""
    clone_path_expected = str(tmp_path / repo_name)
    expected = f"Repository cloned in: {clone_path_expected}"

    # When
    result = git_clone(git_local_repository, clone_path, tmp_path)

    # Then
    assert expected == result


def test_local_clone_with_relative_clone_path(
    tmp_path: Path, git_local_repository: Path
):
    # Given
    clone_path = "folder"
    clone_path_expected = str(tmp_path / clone_path)
    expected = f"Repository cloned in: {clone_path_expected}"

    # When
    result = git_clone(git_local_repository, clone_path, tmp_path)

    # Then
    assert expected == result


def test_error_repo_url(tmp_path: Path, git_local_repository: Path):
    # Given
    wrong_git_local_repository = git_local_repository / "something"
    expected = f"Command 'Error cloning the repository: fatal: repository '{wrong_git_local_repository}' does not exist\n' returned non-zero exit status 128."

    # When
    with pytest.raises(subprocess.CalledProcessError) as error:
        git_clone(wrong_git_local_repository, "", tmp_path)
    result = str(error.value)

    # Then
    assert expected == result
