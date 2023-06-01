from pathlib import Path

from cplighthouse.git import verifica_caminho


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
