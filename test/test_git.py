import os
import zipfile
from pathlib import Path

import pytest

from cplighthouse.git import GitNotFoundError, git_clone, is_git_url, sets_path


@pytest.fixture
def git_local_repository(tmp_path: Path):
    repo_name = "hello-world"
    extract_path = tmp_path / "repository"
    extract_path.mkdir()
    zip_path = Path(f"test/{repo_name}.zip")
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(extract_path)
    return extract_path / repo_name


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
    clone_path = "Repository"
    expected = tmp_path / clone_path

    # When
    result = sets_path(repo_url, tmp_path, clone_path)

    # Then
    assert result == expected


def test_clone_path_outside_base_directory(tmp_path: Path):
    # Given
    repo_url = "https://gitlab.com/unicamp_laser/cplighthouse.git"
    non_existent_absolute_clone_path = tmp_path / "non/existent/path"
    expected = non_existent_absolute_clone_path

    # When
    result = sets_path(repo_url, tmp_path, non_existent_absolute_clone_path)

    # Then
    assert result == expected


def test_existing_repository(tmp_path: Path):
    # Given
    existent_absolute_base_path = tmp_path / "existent/path"
    existent_absolute_base_path.mkdir(parents=True)
    expected = f"The repository already exists at: {existent_absolute_base_path}"

    # When
    with pytest.raises(FileExistsError) as error:
        sets_path("", tmp_path, existent_absolute_base_path)
    result = str(error.value)

    # Then
    assert result == expected


def test_git_error(tmp_path: Path, patched_path: str):
    # Given
    clone_path = tmp_path / "hello-world"
    repo_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    expected = "Git command not found. Please install Git."

    # When
    with pytest.raises(GitNotFoundError) as error:
        git_clone(repo_url, clone_path)
    result = str(error.value)

    # Then
    assert result == expected


def test_execute_clone_returns_clone_path(tmp_path: Path):
    # Given
    repo_name = "hello-world"
    clone_path = tmp_path / repo_name
    repo_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    expected = f"Repository cloned in: {clone_path}"

    # When
    result = git_clone(repo_url, clone_path)

    # Then
    assert result == expected


def test_local_clone(tmp_path: Path, git_local_repository: Path):
    # Given
    clone_path = tmp_path / "Documents"
    clone_path.mkdir()
    expected = f"Repository cloned in: {clone_path}"

    # When
    result = git_clone(git_local_repository, clone_path)

    # Then
    assert expected == result
