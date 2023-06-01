from pathlib import Path

import pytest

from cplighthouse.git import verifica_caminho, verify_existing_directory


def test_empty_clone(tmp_path: Path):
    # Given
    repo_url = "https://gitlab.com/unicamp_laser/cplighthouse.git"
    clone_path = ""
    expected = (tmp_path / "cplighthouse").resolve()
    # When
    result = verifica_caminho(repo_url, tmp_path, clone_path)
    # Then
    assert result == expected


def test_specific_clone(tmp_path: Path):
    # Given
    repo_url = "https://gitlab.com/unicamp_laser/cplighthouse.git"
    clone_path = "Documents"
    expected = (tmp_path / "Documents").resolve()
    # When
    result = verifica_caminho(repo_url, tmp_path, clone_path)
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
