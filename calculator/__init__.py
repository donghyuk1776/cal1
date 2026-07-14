"""Calculator package public interface.

Re-exports the main arithmetic functions and exception classes so that
callers can do ``from calculator import add`` (per SPEC.md section 1),
as well as import the exception types documented as part of the public
API in SPEC.md section 2.1.
"""

from .calculator import (
    CalculatorError,
    DivisionByZeroError,
    InvalidOperandError,
    add,
    divide,
    multiply,
    subtract,
)

__all__ = [
    "add",
    "subtract",
    "multiply",
    "divide",
    "CalculatorError",
    "InvalidOperandError",
    "DivisionByZeroError",
]
