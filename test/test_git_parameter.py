import os
from pathlib import Path

import pytest

from cplighthouse.git_parameter import (
    GitProgressHandler,
    extract_repo_name_from_url,
    git_clone,
    make_progress,
)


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


def test_percentage_of_progress_bar_firt_step():
    # Given
    COUNTING = 4
    END = 2
    END_COUTING_STEP = COUNTING | END
    git_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    progress_git_url = make_progress()
    expected_percentage = 25

    # When
    repo_name = extract_repo_name_from_url(git_url)
    task_id = progress_git_url.add_task(f"[cyan]Cloning {repo_name}", total=100)
    git_handler = GitProgressHandler(task_id, progress_git_url)
    percentage = git_handler.percentage_progress(
        op_code=END_COUTING_STEP, cur_count=10, max_count=10
    )

    # Then
    assert expected_percentage == percentage


def test_percentage_of_progress_bar_second_step():
    # Given
    COMPRESSING = 8
    END = 2
    END_COMPRESSING_STEP = COMPRESSING | END
    git_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    progress_git_url = make_progress()
    expected_percentage = 50

    # When
    repo_name = extract_repo_name_from_url(git_url)
    task_id = progress_git_url.add_task(f"[cyan]Cloning {repo_name}", total=100)
    git_handler = GitProgressHandler(task_id, progress_git_url)
    percentage = git_handler.percentage_progress(
        op_code=END_COMPRESSING_STEP, cur_count=10, max_count=10
    )

    # Then
    assert expected_percentage == percentage


def test_percentage_of_progress_bar_third_step():
    # Given
    RECEIVING = 32
    END = 2
    END_RECEIVING_STEP = RECEIVING | END
    git_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    progress_git_url = make_progress()
    expected_percentage = 75

    # When
    repo_name = extract_repo_name_from_url(git_url)
    task_id = progress_git_url.add_task(f"[cyan]Cloning {repo_name}", total=100)
    git_handler = GitProgressHandler(task_id, progress_git_url)
    percentage = git_handler.percentage_progress(
        op_code=END_RECEIVING_STEP, cur_count=10, max_count=10
    )

    # Then
    assert expected_percentage == percentage


def test_percentage_of_progress_bar_final_step():
    # Given
    RESOLVING = 64
    END = 2
    END_RESOLVING_STEP = RESOLVING | END
    git_url = "https://gitlab.com/Pedro_afb/hello-world.git"
    progress_git_url = make_progress()
    expected_percentage = 100

    # When
    repo_name = extract_repo_name_from_url(git_url)
    task_id = progress_git_url.add_task(f"[cyan]Cloning {repo_name}", total=100)
    git_handler = GitProgressHandler(task_id, progress_git_url)
    percentage = git_handler.percentage_progress(
        op_code=END_RESOLVING_STEP, cur_count=10, max_count=10
    )

    # Then
    assert expected_percentage == percentage
