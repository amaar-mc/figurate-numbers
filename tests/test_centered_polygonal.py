from __future__ import annotations

import pytest

from figurate_numbers import (
    centered_hexagonal,
    centered_polygonal,
    is_centered_polygonal,
)

# ---- centered_polygonal known values ----

def test_centered_triangular_golden() -> None:
    # sides=3 (A005448): 1, 4, 10, 19, 31, 46, 64, 85, 109, 136
    expected = [1, 4, 10, 19, 31, 46, 64, 85, 109, 136]
    for i, val in enumerate(expected, start=1):
        assert centered_polygonal(3, i) == val


def test_centered_square_golden() -> None:
    # sides=4 (A001844): 1, 5, 13, 25, 41, 61, 85, 113, 145, 181
    expected = [1, 5, 13, 25, 41, 61, 85, 113, 145, 181]
    for i, val in enumerate(expected, start=1):
        assert centered_polygonal(4, i) == val


def test_centered_pentagonal_golden() -> None:
    # sides=5 (A005891): 1, 6, 16, 31, 51, 76, 106, 141, 181, 226
    expected = [1, 6, 16, 31, 51, 76, 106, 141, 181, 226]
    for i, val in enumerate(expected, start=1):
        assert centered_polygonal(5, i) == val


def test_centered_hexagonal_golden() -> None:
    # sides=6 (A003215): 1, 7, 19, 37, 61, 91, 127, 169, 217, 271
    expected = [1, 7, 19, 37, 61, 91, 127, 169, 217, 271]
    for i, val in enumerate(expected, start=1):
        assert centered_polygonal(6, i) == val


def test_centered_polygonal_n1_always_one() -> None:
    # First term is always 1 for any sides
    for sides in range(3, 15):
        assert centered_polygonal(sides, 1) == 1


# ---- equivalence: centered_polygonal(6, n) == centered_hexagonal(n) ----

def test_centered_polygonal_6_equals_centered_hexagonal() -> None:
    for n in range(1, 201):
        assert centered_polygonal(6, n) == centered_hexagonal(n)


# ---- validation ----

def test_centered_polygonal_sides_validation() -> None:
    with pytest.raises(ValueError, match="sides must be >= 3"):
        centered_polygonal(2, 5)
    with pytest.raises(ValueError, match="sides must be >= 3"):
        centered_polygonal(0, 5)


def test_centered_polygonal_n_validation() -> None:
    with pytest.raises(ValueError, match="n must be >= 1"):
        centered_polygonal(4, 0)
    with pytest.raises(ValueError, match="n must be >= 1"):
        centered_polygonal(4, -1)


# ---- is_centered_polygonal ----

def test_is_centered_polygonal_triangular_known_true() -> None:
    for val in [1, 4, 10, 19, 31, 46, 64, 85, 109, 136]:
        assert is_centered_polygonal(3, val) is True


def test_is_centered_polygonal_triangular_known_false() -> None:
    for val in [2, 3, 5, 6, 7, 8, 9, 11, 50, 100]:
        assert is_centered_polygonal(3, val) is False


def test_is_centered_polygonal_square_known_true() -> None:
    for val in [1, 5, 13, 25, 41, 61, 85, 113, 145, 181]:
        assert is_centered_polygonal(4, val) is True


def test_is_centered_polygonal_square_known_false() -> None:
    for val in [2, 3, 4, 6, 7, 8, 9, 10, 50, 100]:
        assert is_centered_polygonal(4, val) is False


def test_is_centered_polygonal_hexagonal_round_trip() -> None:
    for n in range(1, 100):
        assert is_centered_polygonal(6, centered_polygonal(6, n)) is True


def test_is_centered_polygonal_round_trip_all_sides() -> None:
    for sides in range(3, 10):
        for n in range(1, 50):
            assert is_centered_polygonal(sides, centered_polygonal(sides, n)) is True


def test_is_centered_polygonal_zero_and_negative() -> None:
    assert is_centered_polygonal(4, 0) is False
    assert is_centered_polygonal(4, -1) is False


def test_is_centered_polygonal_sides_validation() -> None:
    with pytest.raises(ValueError, match="sides must be >= 3"):
        is_centered_polygonal(2, 10)


def test_is_centered_polygonal_near_misses() -> None:
    for sides in range(3, 8):
        for n in range(2, 15):
            cp = centered_polygonal(sides, n)
            if cp > 2:
                assert is_centered_polygonal(sides, cp - 1) is False
            assert is_centered_polygonal(sides, cp + 1) is False
