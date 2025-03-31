import pytest


@pytest.mark.parametrize(
    "num, expected",
    [
        (1, 1),
        (2, 4),
        pytest.param(3, 9, marks=pytest.mark.skip(reason="Known issue with 3")),
    ],
)
def test_square(num, expected):
    assert num * num == expected
