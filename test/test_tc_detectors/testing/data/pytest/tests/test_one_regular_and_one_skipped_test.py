import pytest


@pytest.mark.skip(reason="Feature not ready yet")
def test_skipped():
    assert True


def test_runs_normally():
    assert 2 + 2 == 4
