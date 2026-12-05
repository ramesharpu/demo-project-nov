def add(a: float, b: float) -> float:
    """Return the sum of two values.

    Args:
        a: The first value.
        b: The second value.

    Returns:
        The sum of ``a`` and ``b``.
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtract one value from another.

    Args:
        a: The value to subtract from.
        b: The value to subtract.

    Returns:
        The result of ``a - b``.
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of two values.

    Args:
        a: The first factor.
        b: The second factor.

    Returns:
        The product of ``a`` and ``b``.
    """
    return a * b


def divide(a: float, b: float) -> float:
    """Divide one value by another.

    Args:
        a: The dividend.
        b: The divisor.

    Returns:
        The result of ``a / b``.

    Raises:
        ValueError: If ``b`` is zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def power(a: float, b: float) -> float:
    """Raise a value to the specified power.

    Args:
        a: The base value.
        b: The exponent.

    Returns:
        ``a`` raised to the power of ``b``.

    Raises:
        ValueError: If ``a`` is zero and ``b`` is negative.
    """
    if a == 0 and b < 0:
        raise ValueError("Cannot raise zero to a negative power.")
    return a ** b
