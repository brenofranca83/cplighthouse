import os
from pathlib import Path

import pytest

from cplighthouse.git import (
    FolderNotEmptyError,
    GitNotFoundError,
    RepositoryNotFoundError,
    git_clone,
    is_git_url,
)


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
    expected = f"Clone path is not empty at: {existent_absolute_base_path}"

    # When
    with pytest.raises(FolderNotEmptyError) as error:
        git_clone("", existent_absolute_base_path, tmp_path)
    result = str(error.value)

    # Then
    assert result == expected


def test_git_not_found_error(tmp_path: Path, patched_path: str):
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


def test_local_clone_with_absolute_clone_path(tmp_path: Path, make_git_repo):
    # Given
    empty_repo = make_git_repo("hello-world")
    folder_path = tmp_path / "Documents"
    clone_path = str(folder_path)
    expected = f"Repository cloned in: {clone_path}"

    # When
    result = git_clone(empty_repo, clone_path, tmp_path)

    # Then
    assert expected == result


def test_local_clone_with_empty_clone_path(tmp_path: Path, make_git_repo):
    # Given
    repos_names = ["hello-world"]
    empty_repo = make_git_repo(repos_names)
    clone_path = ""
    clone_path_expected = str(tmp_path / repos_names[0])
    expected = f"Repositories cloned in: {clone_path_expected}"

    # When
    result = git_clone(empty_repo, clone_path, tmp_path)

    # Then
    assert expected == result


def test_local_clone_with_relative_clone_path(tmp_path: Path, make_git_repo):
    # Given
    clone_path = "folder"
    empty_repo = make_git_repo("hello-world")
    clone_path_expected = str(tmp_path / clone_path)
    expected = f"Repository cloned in: {clone_path_expected}"

    # When
    result = git_clone(empty_repo, clone_path, tmp_path)

    # Then
    assert expected == result


def test_error_repo_url(tmp_path: Path, make_git_repo):
    # Given
    empty_repo = make_git_repo("hello-world")
    wrong_git_local_repository = Path(empty_repo) / "something"
    wrong_git_local_repository_str = str(wrong_git_local_repository)
    expected = f"repository '{wrong_git_local_repository_str}' does not exist"

    # When
    with pytest.raises(RepositoryNotFoundError) as error:
        git_clone(wrong_git_local_repository_str, "", tmp_path)
    result = str(error.value)

    # Then
    assert expected == result


def test_local_clone_with_more_than_one_repository(tmp_path: Path, make_git_repo):
    # Given
    repos_names = ["hello-world", "java_repo"]
    empty_repo = make_git_repo(repos_names)
    clone_path = ""
    clone_path_expected = [
        str(tmp_path / repos_names[0]),
        str(tmp_path / repos_names[1]),
    ]
    expected = (
        f"Repositories cloned in: {clone_path_expected[0]}, {clone_path_expected[1]}"
    )

    # When
    result = git_clone(empty_repo, clone_path, tmp_path)

    # Then
    assert expected == result
