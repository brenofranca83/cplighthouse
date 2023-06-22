import shutil
from pathlib import Path

import pytest

from cplighthouse.git import execute_command, sets_path, verify_existing_directory


def test_empty_clone(tmp_path: Path):
    # Given
    repo_url = "https://gitlab.com/unicamp_laser/cplighthouse.git"
    clone_path = ""
    expected = (tmp_path / "cplighthouse").resolve()
    # When
    result = sets_path(repo_url, tmp_path, clone_path)
    # Then
    assert result == expected


def test_specific_clone(tmp_path: Path):
    # Given
    repo_url = "https://gitlab.com/unicamp_laser/cplighthouse.git"
    clone_path = "Documents"
    expected = (tmp_path / "Documents").resolve()
    # When
    result = sets_path(repo_url, tmp_path, clone_path)
    # Then
    assert result == expected


def test_existing_repository_when_clone_path_empty(tmp_path: Path):
    # Given
    clone_path = tmp_path / "cplighthouse"
    clone_path.mkdir()
    expected = f"O repositório já existe em: {clone_path}"
    # When
    with pytest.raises(FileExistsError) as error:
        verify_existing_directory(clone_path)
    result = str(error.value)
    # Then
    assert result == expected


def test_existing_repository_when_clone_path_is_given(tmp_path: Path):
    # Given
    repo_name = "cplighthouse"
    clone_path = tmp_path / "Documents"
    clone_path.mkdir()

    # assuming the repository has already been cloned
    repository_path = clone_path / repo_name
    repository_path.mkdir()
    expected = f"O repositório já existe em: {clone_path}"

    # When
    with pytest.raises(FileExistsError) as error:
        verify_existing_directory(clone_path)

    result = str(error.value)

    # Then
    assert result == expected


def test_execute_command_clone_path_empty(tmp_path: Path):
    # Given
    repo_name = "cplighthouse"
    clone_path = tmp_path / repo_name
    repo_url = "https://gitlab.com/unicamp_laser/cplighthouse.git"
    expected = f"Repository cloned in: {clone_path}"

    # Ensure clone_path is empty
    shutil.rmtree(clone_path, ignore_errors=True)

    # When
    result = execute_command(repo_url, clone_path)

    # Then
    assert result == expected


def test_execute_command_clone_path_is_given(tmp_path: Path):
    # Given
    clone_path = tmp_path / "Documents"
    clone_path.mkdir()
    repo_url = "https://gitlab.com/unicamp_laser/cplighthouse.git"
    # When the command execute successfully it returns 0
    expected = f"Repository cloned in: {clone_path}"

    # Ensure clone_path is empty
    shutil.rmtree(clone_path, ignore_errors=True)

    # When
    result = execute_command(repo_url, clone_path)

    # Then
    assert result == expected
