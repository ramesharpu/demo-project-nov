import pytest

from app import add, subtract, multiply, divide, power


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(2, 3, 5), (-2, 3, 1), (0, 5, 5)],
)
def test_add(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(5, 3, 2), (-2, 3, -5), (5, 5, 0)],
)
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(2, 3, 6), (-2, 3, -6), (0, 5, 0)],
)
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(10, 2, 5), (-10, 2, -5), (7, 2, 3.5)],
)
def test_divide(a, b, expected):
    assert divide(a, b) == expected


def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [(2, 3, 8), (5, 0, 1), (-2, 2, 4)],
)
def test_power(a, b, expected):
    assert power(a, b) == expected


def test_power_zero_with_negative_exponent():
    with pytest.raises(ValueError, match="Cannot raise zero to a negative power"):
        power(0, -1)