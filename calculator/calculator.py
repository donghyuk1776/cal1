"""Calculator module: basic arithmetic operations with input validation.

Implements the public API described in SPEC.md:
- Exception classes: CalculatorError, InvalidOperandError, DivisionByZeroError
- Functions: add, subtract, multiply, divide

All functions validate their operands at entry: only ``int`` or ``float``
values are accepted (``bool`` is explicitly rejected, since ``bool`` is a
subtype of ``int`` in Python but is not considered a valid number here).
"""

from __future__ import annotations


class CalculatorError(Exception):
    """Base exception for the calculator module."""


class InvalidOperandError(CalculatorError, TypeError):
    """Raised when a non-numeric operand is provided."""


class DivisionByZeroError(CalculatorError, ZeroDivisionError):
    """Raised when attempting to divide by zero."""


def _validate_numbers(a, b) -> None:
    """Validate that both ``a`` and ``b`` are ``int`` or ``float``.

    ``bool`` is explicitly rejected even though it is a subclass of ``int``.

    Raises:
        InvalidOperandError: If either ``a`` or ``b`` is not a valid number.
    """
    for value in (a, b):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise InvalidOperandError(
                f"Operand must be int or float, got {type(value).__name__!r}"
            )


def add(a, b):
    """Return ``a + b``."""
    _validate_numbers(a, b)
    return a + b


def subtract(a, b):
    """Return ``a - b``."""
    _validate_numbers(a, b)
    return a - b


def multiply(a, b):
    """Return ``a * b``."""
    _validate_numbers(a, b)
    return a * b


def divide(a, b):
    """Return ``a / b``.

    Raises:
        DivisionByZeroError: If ``b == 0``.
    """
    _validate_numbers(a, b)
    if b == 0:
        raise DivisionByZeroError("Cannot divide by zero")
    return a / b
