"""Tests for advanced.py functions.

This module demonstrates testing complex functions with array inputs and
geometric calculations. These functions require sophisticated equivalence
class analysis considering both structural and value-based classes.

Learning objectives:
- Identify structural equivalence classes (empty, single element, multiple)
- Combine structural and value-based equivalence classes
- Test complex geometric functions with multiple edge cases
- Handle None return values for invalid/no-solution cases
- Test functions with multiple array parameters

Advanced insight: For array-based functions, consider:
1. Structural classes: size, shape, special arrangements
2. Value classes: ranges, special values, relationships
3. Combined classes: interaction between structure and values
"""

import pytest

from testing_examples.advanced import find_intersection_2d, find_max

# ============================================================================
# Tests for find_max(arr)
# ============================================================================
# Structural equivalence classes:
# 1. Empty list → Returns None
# 2. Single element → Returns that element
# 3. Multiple elements, all different → Returns maximum
# 4. Multiple elements, all equal → Returns that value
# 5. Multiple elements with duplicates → Returns maximum
#
# Value-based considerations:
# - Positive numbers only
# - Negative numbers only
# - Mix of positive and negative
# - Contains zero
#
# Boundary values:
# - Empty list: []
# - Single element: [42.0]
# - Maximum at start: [5.0, 1.0, 2.0]
# - Maximum at end: [1.0, 2.0, 5.0]
# - Maximum in middle: [1.0, 5.0, 2.0]
# ============================================================================


def test_find_max_empty_list_returns_none():
    """Test structural equivalence class: empty list.

    Input: []
    Expected behavior: Returns None
    """
    # ARRANGE
    arr = []

    # ACT
    result = find_max(arr)

    # ASSERT
    assert result is None


def test_find_max_single_element():
    """Test structural equivalence class: single element.

    Input: [42.0]
    Expected behavior: Returns 42.0
    """
    # ARRANGE
    arr = [42.0]

    # ACT
    result = find_max(arr)

    # ASSERT
    assert result == 42.0


def test_find_max_multiple_elements():
    """Test structural equivalence class: multiple different elements.

    Input: [3.0, 1.0, 4.0, 1.0, 5.0]
    Expected behavior: Returns 5.0 (maximum value)
    """
    # ARRANGE
    arr = [3.0, 1.0, 4.0, 1.0, 5.0]

    # ACT
    result = find_max(arr)

    # ASSERT
    assert result == 5.0


# TODO: Add test for all elements equal
# Test name: test_find_max_all_elements_equal
# Input: [2.0, 2.0, 2.0]
# Expected result: 2.0


# TODO: Add test for negative numbers
# Test name: test_find_max_negative_numbers
# Input: [-5.0, -1.0, -3.0]
# Expected result: -1.0


# TODO: Add test for mix of positive and negative
# Test name: test_find_max_mixed_signs
# Input: [-2.0, 3.0, -1.0, 1.0]
# Expected result: 3.0


# TODO: Add boundary test for maximum at start
# Test name: test_find_max_maximum_at_start
# Input: [10.0, 1.0, 5.0]
# Expected result: 10.0


# TODO: Add boundary test for maximum at end
# Test name: test_find_max_maximum_at_end
# Input: [1.0, 5.0, 10.0]
# Expected result: 10.0


# ============================================================================
# Tests for find_intersection_2d(x_line, y_line, angle_degrees, origin_x, origin_y)
# ============================================================================
# This is a complex function with multiple dimensions of equivalence classes:
#
# Structural classes (array inputs):
# 1. Minimum valid line (2 points, 1 segment)
# 2. Multiple segments (3+ points)
# 3. Mismatched array lengths → Raises ValueError
# 4. Too few points (< 2) → Raises ValueError
#
# Geometric/value classes (angle and position):
# 5. Vertical ray (90° or 270°)
# 6. Horizontal ray (0° or 180°)
# 7. Diagonal ray (other angles)
# 8. Ray intersects line → Returns (x, y, distance)
# 9. Ray misses line (pointing away) → Returns (None, None, None)
# 10. Ray parallel to line segment → Special handling
#
# Boundary values:
# - Intersection at segment endpoint
# - Intersection at origin
# - Ray origin on the line
# - Multiple potential intersections (should return first)
# ============================================================================


def test_find_intersection_2d_horizontal_ray_intersects_vertical_line():
    """Test basic intersection: horizontal ray intersects vertical line.

    Line: vertical at x=5.0 from y=0.0 to y=10.0
    Ray: horizontal (0°) from origin (0, 5)
    Expected: Intersection at (5.0, 5.0) with distance 5.0
    """
    # ARRANGE
    x_line = [5.0, 5.0]
    y_line = [0.0, 10.0]
    angle_degrees = 0.0  # Horizontal ray pointing right
    origin_x = 0.0
    origin_y = 5.0

    # ACT
    x_int, y_int, distance = find_intersection_2d(x_line, y_line, angle_degrees, origin_x, origin_y)

    # ASSERT
    assert x_int is not None
    assert y_int is not None
    assert distance is not None
    assert abs(x_int - 5.0) < 1e-10
    assert abs(y_int - 5.0) < 1e-10
    assert abs(distance - 5.0) < 1e-10


def test_find_intersection_2d_no_intersection_ray_pointing_away():
    """Test no intersection: ray pointing away from line.

    Line: vertical at x=5.0 from y=0.0 to y=10.0
    Ray: horizontal (180°) from origin (0, 5) pointing left
    Expected: No intersection (None, None, None)
    """
    # ARRANGE
    x_line = [5.0, 5.0]
    y_line = [0.0, 10.0]
    angle_degrees = 180.0  # Horizontal ray pointing left (away from line)
    origin_x = 0.0
    origin_y = 5.0

    # ACT
    x_int, y_int, distance = find_intersection_2d(x_line, y_line, angle_degrees, origin_x, origin_y)

    # ASSERT
    assert x_int is None
    assert y_int is None
    assert distance is None


def test_find_intersection_2d_mismatched_array_lengths_raises_error():
    """Test validation: mismatched array lengths.

    x_line has 2 elements, y_line has 3 elements
    Expected: Raises ValueError
    """
    # ARRANGE
    x_line = [0.0, 5.0]
    y_line = [0.0, 5.0, 10.0]  # Mismatched length
    angle_degrees = 0.0

    # ACT & ASSERT
    with pytest.raises(ValueError, match="same length"):
        find_intersection_2d(x_line, y_line, angle_degrees)


# TODO: Add test for too few points (< 2)
# Test name: test_find_intersection_2d_too_few_points_raises_error
# Input: x_line=[5.0], y_line=[5.0] (only 1 point)
# Expected: Raises ValueError


# TODO: Add test for vertical ray
# Test name: test_find_intersection_2d_vertical_ray_upward
# Line: horizontal from (0, 10) to (10, 10)
# Ray: vertical upward (90°) from origin (5, 0)
# Expected: Intersection at (5.0, 10.0)


# TODO: Add test for diagonal ray
# Test name: test_find_intersection_2d_diagonal_ray_45_degrees
# Line: horizontal from (0, 5) to (10, 5)
# Ray: 45° upward from origin (0, 0)
# Expected: Intersection at (5.0, 5.0)


# TODO: Add test for multiple segments, intersection in second segment
# Test name: test_find_intersection_2d_multiple_segments
# Line: [(0, 0), (5, 0), (10, 5)] - two segments
# Ray: horizontal (0°) from origin (0, 3)
# Expected: Should intersect second segment


# TODO: Add test for intersection at segment endpoint
# Test name: test_find_intersection_2d_intersection_at_endpoint
# Line: from (0, 0) to (10, 0)
# Ray: 45° upward from origin (-10, -10)
# Expected: Should intersect at or near (0, 0)


# TODO: Add test for origin on the line
# Test name: test_find_intersection_2d_origin_on_line
# Line: from (0, 0) to (10, 0)
# Ray: any angle from origin (5, 0)
# Expected: Immediate intersection at origin (distance ≈ 0)


# TODO: Add test for ray behind origin (should not intersect)
# Test name: test_find_intersection_2d_segment_behind_origin
# Line: from (-10, 5) to (-5, 5)
# Ray: horizontal (0°) from origin (0, 5) pointing right
# Expected: No intersection (line is behind ray origin)


# TODO: Add test for downward vertical ray
# Test name: test_find_intersection_2d_vertical_ray_downward
# Line: horizontal from (0, -10) to (10, -10)
# Ray: vertical downward (270°) from origin (5, 0)
# Expected: Intersection at (5.0, -10.0)
