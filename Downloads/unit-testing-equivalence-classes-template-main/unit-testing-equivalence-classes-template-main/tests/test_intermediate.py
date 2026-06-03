"""Tests for intermediate.py functions.

This module demonstrates testing functions with multiple parameters or
special return values (like None for invalid cases).

Learning objectives:
- Identify equivalence classes for multi-parameter functions
- Understand that equivalence classes depend on behavior, not parameter count
- Test functions that return None for special cases
- Test geometric/mathematical functions with angle considerations

Key insight: A function with 3 parameters might have only 3 equivalence classes
if behavior depends on a combination (like sum) rather than individual values.
"""

from testing_examples.intermediate import (
    calculate_ray_slope,
    reciprocal_sum,
    triangle_type,
)

# ============================================================================
# Tests for reciprocal_sum(x, y, z)
# ============================================================================
# Equivalence classes (based on sum, not individual parameters!):
# 1. Positive sum (x+y+z > 0) → Returns positive reciprocal
# 2. Negative sum (x+y+z < 0) → Returns negative reciprocal
# 3. Zero sum (|x+y+z| < 1e-10) → Raises ZeroDivisionError
#
# Key insight: Despite 3 parameters, only 3 equivalence classes exist
# because behavior depends on the sum, not individual parameter values.
#
# Boundary values:
# - Sum exactly zero: reciprocal_sum(1.0, -1.0, 0.0)
# - Sum very close to zero: reciprocal_sum(1.0, -1.0, 1e-11)
# ============================================================================


def test_reciprocal_sum_positive_sum():
    """Test equivalence class: positive sum (x+y+z > 0).

    Representative values: x=1.0, y=2.0, z=3.0 (sum = 6.0)
    Expected behavior: Returns positive reciprocal (1/6 ≈ 0.1667)
    """
    # ARRANGE
    x, y, z = 1.0, 2.0, 3.0

    # ACT
    result = reciprocal_sum(x, y, z)

    # ASSERT
    assert abs(result - (1.0 / 6.0)) < 1e-10


# TODO: Add test for negative sum equivalence class
# Test name: test_reciprocal_sum_negative_sum
# Representative values: x=-5.0, y=2.0, z=1.0 (sum = -2.0)
# Expected result: -0.5


# TODO: Add test for zero sum equivalence class
# Test name: test_reciprocal_sum_zero_sum_raises_error
# Representative values: x=1.0, y=-1.0, z=0.0 (sum = 0.0)
# Expected: Raises ZeroDivisionError


# TODO: Add boundary test for sum very close to zero
# Test name: test_reciprocal_sum_near_zero_sum_raises_error
# Input: x=1.0, y=-1.0, z=1e-11 (sum < tolerance)
# Expected: Raises ZeroDivisionError


# ============================================================================
# Tests for calculate_ray_slope(angle_degrees)
# ============================================================================
# Equivalence classes (based on angle):
# 1. Vertical upward (angle = 90°) → Returns None
# 2. Vertical downward (angle = -90°) → Returns None
# 3. Upward angles (0° < angle < 90°) → Returns positive slope
# 4. Downward angles (-90° < angle < 0°) → Returns negative slope
# 5. Horizontal (angle = 0°) → Returns 0.0
#
# Boundary values:
# - Exactly 90°, -90° (vertical cases)
# - Exactly 0° (horizontal)
# - 45° (slope = 1.0)
# - -45° (slope = -1.0)
# - Values close to vertical: 89.9999°, -89.9999°
# ============================================================================


def test_calculate_ray_slope_upward_angle():
    """Test equivalence class: upward angles (0° < angle < 90°).

    Representative value: angle = 45.0°
    Expected behavior: Returns positive slope (tan(45°) = 1.0)
    """
    # ARRANGE
    angle = 45.0

    # ACT
    slope = calculate_ray_slope(angle)

    # ASSERT
    assert slope is not None
    assert abs(slope - 1.0) < 1e-10


# TODO: Add test for downward angles equivalence class
# Test name: test_calculate_ray_slope_downward_angle
# Representative value: angle = -45.0°
# Expected result: -1.0 (tan(-45°) = -1.0)


# TODO: Add test for horizontal angle
# Test name: test_calculate_ray_slope_horizontal
# Input: angle = 0.0°
# Expected result: 0.0


# TODO: Add test for vertical upward angle
# Test name: test_calculate_ray_slope_vertical_upward_returns_none
# Input: angle = 90.0°
# Expected result: None


# TODO: Add test for vertical downward angle
# Test name: test_calculate_ray_slope_vertical_downward_returns_none
# Input: angle = -90.0°
# Expected result: None


# TODO: Add boundary test for angle very close to vertical
# Test name: test_calculate_ray_slope_near_vertical
# Input: angle = 89.9999° (close to but not exactly 90°)
# Expected: Should return a very large positive number (not None)


# ============================================================================
# Tests for triangle_type(a, b, c)
# ============================================================================
# Equivalence classes:
# 1. Equilateral: all sides equal → Returns "equilateral"
# 2. Isosceles: exactly two sides equal → Returns "isosceles"
# 3. Scalene: all sides different → Returns "scalene"
# 4. Invalid: violates triangle inequality → Returns "invalid"
# 5. Invalid: any side ≤ 0 → Raises ValueError
#
# Boundary values:
# - Exactly equal sides (considering floating-point tolerance)
# - Triangle inequality boundaries: (a+b = c, a+b just > c)
# - Very small positive values (near zero)
# ============================================================================


def test_triangle_type_equilateral():
    """Test equivalence class: equilateral triangle (all sides equal).

    Representative values: a=3.0, b=3.0, c=3.0
    Expected behavior: Returns "equilateral"
    """
    # ARRANGE
    a, b, c = 3.0, 3.0, 3.0

    # ACT
    result = triangle_type(a, b, c)

    # ASSERT
    assert result == "equilateral"


def test_triangle_type_isosceles():
    """Test equivalence class: isosceles triangle (two sides equal).

    Representative values: a=3.0, b=3.0, c=4.0
    Expected behavior: Returns "isosceles"
    """
    # ARRANGE
    a, b, c = 3.0, 3.0, 4.0

    # ACT
    result = triangle_type(a, b, c)

    # ASSERT
    assert result == "isosceles"


# TODO: Add test for scalene triangle
# Test name: test_triangle_type_scalene
# Representative values: a=3.0, b=4.0, c=5.0
# Expected result: "scalene"


# TODO: Add test for invalid triangle (violates triangle inequality)
# Test name: test_triangle_type_invalid_triangle_inequality
# Representative values: a=1.0, b=2.0, c=10.0 (1+2 < 10)
# Expected result: "invalid"


# TODO: Add test for non-positive side length
# Test name: test_triangle_type_zero_side_raises_error
# Input: a=0.0, b=3.0, c=4.0
# Expected: Raises ValueError


# TODO: Add test for negative side length
# Test name: test_triangle_type_negative_side_raises_error
# Input: a=-1.0, b=3.0, c=4.0
# Expected: Raises ValueError


# TODO: Add boundary test for triangle inequality
# Test name: test_triangle_type_boundary_triangle_inequality
# Input: a=3.0, b=4.0, c=7.0 (a+b = c, exactly on boundary)
# Expected result: "invalid" (degenerate triangle)


# TODO: Add test for isosceles with different pair of equal sides
# Test name: test_triangle_type_isosceles_different_pair
# Input: a=3.0, b=4.0, c=3.0 (first and third side equal)
# Expected result: "isosceles"
