import pytest


@pytest.mark.skip(reason="Known issue")
@pytest.mark.parametrize("num, expected", [(1, 1), (2, 4), (3, 9)])
def test_square(num, expected):
    assert num * num == expected


def test_runs_normally():
    assert 2 + 2 == 4  # This will run
