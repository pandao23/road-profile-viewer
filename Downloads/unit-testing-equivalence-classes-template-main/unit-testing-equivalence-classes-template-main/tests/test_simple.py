"""Tests for simple.py functions.

This module demonstrates how to test functions with single parameters.
Each function has 2-3 equivalence classes that students must identify and test.

Learning objectives:
- Apply AAA (Arrange-Act-Assert) pattern
- Write one test per equivalence class
- Use descriptive test names
- Test boundary values
- Handle exceptions properly
"""

import pytest

from testing_examples.simple import absolute_value, reciprocal, sign

# ============================================================================
# Tests for reciprocal(x)
# ============================================================================
# Equivalence classes for reciprocal(x):
# 1. Positive numbers (x > 0) → Returns positive reciprocal
# 2. Negative numbers (x < 0) → Returns negative reciprocal
# 3. Zero (x ≈ 0) → Raises ZeroDivisionError
#
# Boundary values to test:
# - x = 0.0 (exactly zero)
# - x = 1e-10 (very small positive, might be treated as zero)
# - x = -1e-10 (very small negative, might be treated as zero)
# ============================================================================


def test_reciprocal_positive_number():
    """Test equivalence class: positive numbers (x > 0).

    Representative value: x = 2.0
    Expected behavior: Returns positive result (0.5)
    """
    # ARRANGE
    input_value = 2.0

    # ACT
    result = reciprocal(input_value)

    # ASSERT
    assert abs(result - 0.5) < 1e-10


def test_reciprocal_negative_number():
    """Test equivalence class: negative numbers (x < 0).

    Representative value: x = -4.0
    Expected behavior: Returns negative result (-0.25)
    """
    # ARRANGE
    input_value = -4.0

    # ACT
    result = reciprocal(input_value)

    # ASSERT
    assert abs(result + 0.25) < 1e-10


def test_reciprocal_zero_raises_error():
    """Test equivalence class: zero input should raise ZeroDivisionError."""
    # ARRANGE
    input_value = 0.0

    # ACT / ASSERT
    with pytest.raises(ZeroDivisionError, match="Cannot calculate reciprocal of zero"):
        reciprocal(input_value)


def test_reciprocal_very_small_positive_treated_as_zero():
    """Test boundary behavior for a very small positive value near zero."""
    # ARRANGE
    input_value = 1e-11

    # ACT / ASSERT
    with pytest.raises(ZeroDivisionError):
        reciprocal(input_value)


# ============================================================================
# Tests for absolute_value(x)
# ============================================================================
# Equivalence classes for absolute_value(x):
# 1. Positive numbers (x > 0) → Returns x unchanged
# 2. Negative numbers (x < 0) → Returns -x (positive)
# 3. Zero (x = 0) → Returns 0
#
# Boundary values to test:
# - x = 0.0 (boundary between positive and negative)
# - x values very close to zero
# ============================================================================


def test_absolute_value_positive_number():
    """Test equivalence class: positive numbers (x > 0)."""
    # ARRANGE
    input_value = 5.0

    # ACT
    result = absolute_value(input_value)

    # ASSERT
    assert result == 5.0


def test_absolute_value_negative_number():
    """Test equivalence class: negative numbers (x < 0)."""
    # ARRANGE
    input_value = -3.0

    # ACT
    result = absolute_value(input_value)

    # ASSERT
    assert result == 3.0


def test_absolute_value_zero():
    """Test equivalence class: zero input returns zero."""
    # ARRANGE
    input_value = 0.0

    # ACT
    result = absolute_value(input_value)

    # ASSERT
    assert result == 0.0


# ============================================================================
# Tests for sign(x)
# ============================================================================
# Equivalence classes for sign(x):
# 1. Positive numbers (x > 0) → Returns 1
# 2. Negative numbers (x < 0) → Returns -1
# 3. Zero (x ≈ 0) → Returns 0
#
# Boundary values to test:
# - x = 0.0 (exactly zero)
# - x = 1e-10 (very small positive, might be treated as zero)
# - x = -1e-10 (very small negative, might be treated as zero)
# ============================================================================


def test_sign_positive_number():
    """Test equivalence class: positive numbers return 1."""
    # ARRANGE
    input_value = 5.0

    # ACT
    result = sign(input_value)

    # ASSERT
    assert result == 1


def test_sign_negative_number():
    """Test equivalence class: negative numbers return -1."""
    # ARRANGE
    input_value = -3.0

    # ACT
    result = sign(input_value)

    # ASSERT
    assert result == -1


def test_sign_zero():
    """Test equivalence class: zero returns 0."""
    # ARRANGE
    input_value = 0.0

    # ACT
    result = sign(input_value)

    # ASSERT
    assert result == 0


def test_sign_very_small_positive_treated_as_zero():
    """Test boundary behavior for a very small positive value near zero."""
    # ARRANGE
    input_value = 1e-11

    # ACT
    result = sign(input_value)

    # ASSERT
    assert result == 0
