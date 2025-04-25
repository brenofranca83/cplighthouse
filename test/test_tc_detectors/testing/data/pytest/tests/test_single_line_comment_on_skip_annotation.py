import pytest


@pytest.mark.skip
# This test is temporarily disabled
def test_skipped():
    assert True


def test_regular():
    assert 2 + 2 == 4
