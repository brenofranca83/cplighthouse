import os
from pathlib import Path

import pytest

from cplighthouse.git_parameter import git_clone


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


def test_percentage_of_progress_bar_firt_step(make_git_progress_handler):
    # Given
    git_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    expected_percentage = 25
    git_handler = make_git_progress_handler(git_url)

    # When
    percentage = git_handler.percentage_progress(
        op_code=git_handler.END_COUTING_STEP, cur_count=10, max_count=10
    )

    # Then
    assert expected_percentage == percentage


def test_percentage_of_progress_bar_second_step(make_git_progress_handler):
    # Given
    git_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    expected_percentage = 50
    git_handler = make_git_progress_handler(git_url)

    # When

    percentage = git_handler.percentage_progress(
        op_code=git_handler.END_COMPRESSING_STEP, cur_count=10, max_count=10
    )

    # Then
    assert expected_percentage == percentage


def test_percentage_of_progress_bar_third_step(make_git_progress_handler):
    # Given
    git_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    expected_percentage = 75
    git_handler = make_git_progress_handler(git_url)

    # When

    percentage = git_handler.percentage_progress(
        op_code=git_handler.END_RECEIVING_STEP, cur_count=10, max_count=10
    )

    # Then
    assert expected_percentage == percentage


def test_percentage_of_progress_bar_final_step(make_git_progress_handler):
    # Given
    git_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    expected_percentage = 100
    git_handler = make_git_progress_handler(git_url)

    # When

    percentage = git_handler.percentage_progress(
        op_code=git_handler.END_RESOLVING_STEP, cur_count=10, max_count=10
    )

    # Then
    assert expected_percentage == percentage
