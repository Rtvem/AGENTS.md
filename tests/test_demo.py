import pytest

from demo import add


@pytest.mark.parametrize(
    ("left", "right", "expected"),
    [(2, 3, 5), (-2, 3, 1), (0, 0, 0), (-4, -3, -7)],
)
def test_add(left, right, expected):
    assert add(left, right) == expected
