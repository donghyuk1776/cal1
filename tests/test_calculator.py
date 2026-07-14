"""Pytest unit tests for the calculator module (SPEC.md section 5).

Covers:
- Normal cases for each operation (int, float, negative, zero)
- divide-by-zero exception
- Invalid (non-numeric) operand types: bool, str, None, list
- Boundary values (e.g. add(0, 0), multiply(0, 100))
"""

import pytest

from calculator import (
    CalculatorError,
    DivisionByZeroError,
    InvalidOperandError,
    add,
    divide,
    multiply,
    subtract,
)


# ---------------------------------------------------------------------------
# add
# ---------------------------------------------------------------------------

class TestAdd:
    def test_two_ints(self):
        assert add(2, 3) == 5

    def test_float_and_int(self):
        assert add(2.5, 1) == 3.5

    def test_negative_numbers(self):
        assert add(-2, -3) == -5

    def test_negative_and_positive(self):
        assert add(-5, 3) == -2

    def test_zero_boundary(self):
        assert add(0, 0) == 0

    def test_float_zero(self):
        assert add(0.0, 0) == 0


# ---------------------------------------------------------------------------
# subtract
# ---------------------------------------------------------------------------

class TestSubtract:
    def test_two_ints(self):
        assert subtract(5, 3) == 2

    def test_float_and_int(self):
        assert subtract(5.5, 2) == 3.5

    def test_negative_result(self):
        assert subtract(3, 5) == -2

    def test_negative_numbers(self):
        assert subtract(-2, -3) == 1

    def test_zero_boundary(self):
        assert subtract(0, 0) == 0


# ---------------------------------------------------------------------------
# multiply
# ---------------------------------------------------------------------------

class TestMultiply:
    def test_two_ints(self):
        assert multiply(3, 4) == 12

    def test_int_and_float(self):
        assert multiply(4, 2.5) == 10.0

    def test_negative_numbers(self):
        assert multiply(-2, 3) == -6

    def test_two_negative_numbers(self):
        assert multiply(-2, -3) == 6

    def test_zero_boundary(self):
        assert multiply(0, 100) == 0

    def test_zero_and_negative(self):
        assert multiply(0, -5) == 0


# ---------------------------------------------------------------------------
# divide
# ---------------------------------------------------------------------------

class TestDivide:
    def test_two_ints(self):
        assert divide(6, 3) == 2.0

    def test_float_result(self):
        assert divide(7, 2) == 3.5

    def test_negative_numbers(self):
        assert divide(-6, 3) == -2.0

    def test_zero_numerator_boundary(self):
        assert divide(0, 5) == 0.0

    def test_division_by_zero_raises_division_by_zero_error(self):
        with pytest.raises(DivisionByZeroError):
            divide(1, 0)

    def test_division_by_zero_is_zero_division_error(self):
        with pytest.raises(ZeroDivisionError):
            divide(1, 0)

    def test_division_by_zero_is_calculator_error(self):
        with pytest.raises(CalculatorError):
            divide(1, 0)

    def test_division_by_zero_with_float_zero(self):
        with pytest.raises(DivisionByZeroError):
            divide(5, 0.0)


# ---------------------------------------------------------------------------
# Invalid operand types (non-numeric): str, None, bool, list
# ---------------------------------------------------------------------------

class TestInvalidOperands:
    @pytest.mark.parametrize("func", [add, subtract, multiply, divide])
    @pytest.mark.parametrize(
        "invalid_value",
        ["1", None, True, False, [1, 2]],
        ids=["str", "none", "bool_true", "bool_false", "list"],
    )
    def test_first_operand_invalid_raises_invalid_operand_error(self, func, invalid_value):
        with pytest.raises(InvalidOperandError):
            func(invalid_value, 2)

    @pytest.mark.parametrize("func", [add, subtract, multiply, divide])
    @pytest.mark.parametrize(
        "invalid_value",
        ["1", None, True, False, [1, 2]],
        ids=["str", "none", "bool_true", "bool_false", "list"],
    )
    def test_second_operand_invalid_raises_invalid_operand_error(self, func, invalid_value):
        with pytest.raises(InvalidOperandError):
            func(1, invalid_value)

    def test_string_operand_raises(self):
        with pytest.raises(InvalidOperandError):
            add("1", 2)

    def test_none_operand_raises(self):
        with pytest.raises(InvalidOperandError):
            add(None, 2)

    def test_bool_true_operand_raises(self):
        with pytest.raises(InvalidOperandError):
            add(True, 1)

    def test_bool_false_operand_raises(self):
        with pytest.raises(InvalidOperandError):
            add(False, 1)

    def test_list_operand_raises(self):
        with pytest.raises(InvalidOperandError):
            add([1, 2], 3)

    def test_invalid_operand_is_type_error(self):
        with pytest.raises(TypeError):
            subtract("1", 2)

    def test_invalid_operand_is_calculator_error(self):
        with pytest.raises(CalculatorError):
            multiply(None, 2)

    def test_second_operand_invalid_for_divide(self):
        with pytest.raises(InvalidOperandError):
            divide(1, "0")


if __name__ == "__main__":
    import sys

    sys.exit(pytest.main([__file__]))
