import pytest
import utils


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (1, 2, 3),
        (2, 3, 5),
        (3, 4, 7),
    ],
)
def test_add(a, b, expected):
    result = utils.add(a, b)
    assert result == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 2, 3),
        (10, 3, 7),
    ],
)
def test_subtract(a, b, expected):
    result = utils.subtract(a, b)
    assert result == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 6),
        (4, 5, 20),
    ],
)
def test_multiply(a, b, expected):
    result = utils.multiply(a, b)
    assert result == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (6, 2, 3.0),
        (10, 5, 2.0),
    ],
)
def test_divide(a, b, expected):
    result = utils.divide(a, b)
    assert result == expected
