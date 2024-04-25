import os
from pathlib import Path
from unittest.mock import patch

import pytest

from cplighthouse.git_parameter import GitProgressHandler, git_clone


@pytest.fixture
def patched_path(tmp_path: Path):
    original_path = os.environ["PATH"]
    path = str(tmp_path)
    os.environ["PATH"] = path
    yield path
    os.environ["PATH"] = original_path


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
    repo_name = "hello-world"
    empty_repo = make_git_repo(repo_name)
    clone_path = ""
    clone_path_expected = str(tmp_path / repo_name)
    expected = f"Repository cloned in: {clone_path_expected}"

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


def percentage_of_progress_bar(git_handler, mock, step_code, expected_percentage):
    # Given
    cur_count = 100
    max_count = 100

    # When
    git_handler.update(step_code, cur_count, max_count)
    percentage = mock.update.call_args[1]["completed"]

    # Then
    assert percentage == expected_percentage


@pytest.mark.parametrize(
    "step_code, expected_percentage",
    [
        (
            GitProgressHandler.COUNTING | GitProgressHandler.END,
            GitProgressHandler.STEP_COUNTING,
        ),
        (
            GitProgressHandler.COMPRESSING | GitProgressHandler.END,
            GitProgressHandler.STEP_COMPRESSING,
        ),
        (
            GitProgressHandler.RECEIVING | GitProgressHandler.END,
            GitProgressHandler.STEP_RECEIVING,
        ),
        (GitProgressHandler.RESOLVING | GitProgressHandler.END, 100),
    ],
)
@patch("rich.progress.Progress")
def test_percentage_of_progress_bar_parametrized(
    mock, make_git_progress_handler, step_code, expected_percentage
):
    git_handler = make_git_progress_handler(mock)
    percentage_of_progress_bar(git_handler, mock, step_code, expected_percentage)
