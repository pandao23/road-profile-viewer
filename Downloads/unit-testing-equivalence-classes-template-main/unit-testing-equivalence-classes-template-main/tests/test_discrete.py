"""Tests for discrete.py functions.

This module demonstrates testing functions with discrete (finite) outputs.
For discrete functions, equivalence classes often correspond directly to
the possible output values.

Learning objectives:
- Identify equivalence classes for discrete outputs
- Test all possible output values
- Test boundary values between output categories
- Handle invalid inputs properly

IMPORTANT: For discrete functions with N possible outputs, you should have
at least N test cases to ensure all output values can be produced.
"""

from testing_examples.discrete import calculate_grade, day_type, is_even

# ============================================================================
# Tests for calculate_grade(score)
# ============================================================================
# Equivalence classes (one per grade):
# 1. A grade: 90 ≤ score ≤ 100 → Returns "A"
# 2. B grade: 80 ≤ score < 90 → Returns "B"
# 3. C grade: 70 ≤ score < 80 → Returns "C"
# 4. D grade: 60 ≤ score < 70 → Returns "D"
# 5. F grade: 0 ≤ score < 60 → Returns "F"
# 6. Invalid: score < 0 or score > 100 → Raises ValueError
#
# Boundary values to test:
# - Exact boundaries: 90.0, 80.0, 70.0, 60.0
# - Just above boundaries: 90.1, 80.1, 70.1, 60.1
# - Just below boundaries: 89.9, 79.9, 69.9, 59.9
# - Edge cases: 0.0, 100.0, -0.1, 100.1
# ============================================================================


def test_calculate_grade_returns_a():
    """Test equivalence class: A grade (90 ≤ score ≤ 100).

    Representative value: score = 95.0
    Expected behavior: Returns "A"
    """
    # ARRANGE
    score = 95.0

    # ACT
    grade = calculate_grade(score)

    # ASSERT
    assert grade == "A"


def test_calculate_grade_returns_b():
    """Test equivalence class: B grade (80 ≤ score < 90).

    Representative value: score = 85.0
    Expected behavior: Returns "B"
    """
    # ARRANGE
    score = 85.0

    # ACT
    grade = calculate_grade(score)

    # ASSERT
    assert grade == "B"


# TODO: Add test for C grade equivalence class
# Test name: test_calculate_grade_returns_c
# Representative value: score = 75.0
# Expected result: "C"


# TODO: Add test for D grade equivalence class
# Test name: test_calculate_grade_returns_d
# Representative value: score = 65.0
# Expected result: "D"


# TODO: Add test for F grade equivalence class
# Test name: test_calculate_grade_returns_f
# Representative value: score = 50.0
# Expected result: "F"


# TODO: Add boundary value test for exactly 90.0 (boundary between B and A)
# Test name: test_calculate_grade_boundary_90_returns_a
# Input: score = 90.0
# Expected result: "A"


# TODO: Add boundary value test for 89.9 (just below A threshold)
# Test name: test_calculate_grade_boundary_89_9_returns_b
# Input: score = 89.9
# Expected result: "B"


# TODO: Add test for score above valid range
# Test name: test_calculate_grade_above_100_raises_error
# Input: score = 101.0
# Expected: Raises ValueError


# TODO: Add test for score below valid range
# Test name: test_calculate_grade_below_0_raises_error
# Input: score = -1.0
# Expected: Raises ValueError


# ============================================================================
# Tests for is_even(n)
# ============================================================================
# Equivalence classes (one per output):
# 1. Even numbers → Returns True
# 2. Odd numbers → Returns False
#
# Additional considerations:
# - Zero (special case, but is even)
# - Negative numbers (can be even or odd)
#
# Boundary values:
# - n = 0 (zero is even)
# - n = 1 (smallest positive odd)
# - n = 2 (smallest positive even > 0)
# - Negative values: -1, -2
# ============================================================================


def test_is_even_positive_even_number():
    """Test equivalence class: even numbers (n % 2 == 0).

    Representative value: n = 4
    Expected behavior: Returns True
    """
    # ARRANGE
    n = 4

    # ACT
    result = is_even(n)

    # ASSERT
    assert result is True


# TODO: Add test for odd numbers equivalence class
# Test name: test_is_even_positive_odd_number
# Representative value: n = 7
# Expected result: False


# TODO: Add test for zero
# Test name: test_is_even_zero
# Input: n = 0
# Expected result: True (zero is even!)


# TODO: Add test for negative even number
# Test name: test_is_even_negative_even_number
# Input: n = -2
# Expected result: True


# TODO: Add test for negative odd number
# Test name: test_is_even_negative_odd_number
# Input: n = -3
# Expected result: False


# ============================================================================
# Tests for day_type(day)
# ============================================================================
# Equivalence classes (one per output):
# 1. Weekdays → Returns "weekday"
# 2. Weekend days → Returns "weekend"
# 3. Invalid inputs → Returns "invalid"
#
# Additional considerations:
# - Case insensitivity (Monday vs monday vs MONDAY)
# - All 7 valid day names should be tested
# - Invalid inputs (typos, numbers, empty strings)
# ============================================================================


def test_day_type_monday_is_weekday():
    """Test equivalence class: weekdays.

    Representative value: "Monday"
    Expected behavior: Returns "weekday"
    """
    # ARRANGE
    day = "Monday"

    # ACT
    result = day_type(day)

    # ASSERT
    assert result == "weekday"


def test_day_type_saturday_is_weekend():
    """Test equivalence class: weekend days.

    Representative value: "Saturday"
    Expected behavior: Returns "weekend"
    """
    # ARRANGE
    day = "Saturday"

    # ACT
    result = day_type(day)

    # ASSERT
    assert result == "weekend"


# TODO: Add tests for all other weekdays (Tuesday through Friday)
# to ensure complete coverage of weekday equivalence class


# TODO: Add test for Sunday to complete weekend equivalence class
# Test name: test_day_type_sunday_is_weekend


# TODO: Add test for case insensitivity
# Test name: test_day_type_case_insensitive
# Input: "monday" (lowercase)
# Expected result: "weekday"


# TODO: Add test for invalid input
# Test name: test_day_type_invalid_input
# Input: "InvalidDay"
# Expected result: "invalid"


# TODO: Add test for empty string
# Test name: test_day_type_empty_string
# Input: ""
# Expected result: "invalid"
