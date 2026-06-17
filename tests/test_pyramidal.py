from __future__ import annotations

import pytest

from figurate_numbers import (
    inverse_square_pyramidal,
    inverse_tetrahedral,
    is_square_pyramidal,
    is_tetrahedral,
    square_pyramidal,
    tetrahedral,
)

# ---- tetrahedral known values (A000292) ----

def test_tetrahedral_golden() -> None:
    expected = [1, 4, 10, 20, 35, 56, 84, 120, 165, 220]
    for i, val in enumerate(expected, start=1):
        assert tetrahedral(i) == val


def test_tetrahedral_n1() -> None:
    assert tetrahedral(1) == 1


def test_tetrahedral_large() -> None:
    # n=20: 20*21*22/6 = 1540
    assert tetrahedral(20) == 1540


def test_tetrahedral_validation() -> None:
    with pytest.raises(ValueError, match="n must be >= 1"):
        tetrahedral(0)
    with pytest.raises(ValueError, match="n must be >= 1"):
        tetrahedral(-3)


# ---- is_tetrahedral ----

def test_is_tetrahedral_known_true() -> None:
    for val in [1, 4, 10, 20, 35, 56, 84, 120, 165, 220]:
        assert is_tetrahedral(val) is True


def test_is_tetrahedral_known_false() -> None:
    for val in [2, 3, 5, 6, 7, 8, 9, 11, 50, 100]:
        assert is_tetrahedral(val) is False


def test_is_tetrahedral_zero_and_negative() -> None:
    assert is_tetrahedral(0) is False
    assert is_tetrahedral(-1) is False


def test_is_tetrahedral_round_trip() -> None:
    for n in range(1, 100):
        assert is_tetrahedral(tetrahedral(n)) is True


def test_is_tetrahedral_near_misses() -> None:
    # Values one away from tetrahedral numbers
    for n in range(2, 20):
        t = tetrahedral(n)
        assert is_tetrahedral(t - 1) is False
        assert is_tetrahedral(t + 1) is False


# ---- inverse_tetrahedral ----

def test_inverse_tetrahedral_round_trip() -> None:
    for n in range(1, 100):
        assert inverse_tetrahedral(tetrahedral(n)) == n


def test_inverse_tetrahedral_non_member() -> None:
    for val in [2, 3, 5, 6, 7, 8, 9, 11, 50, 100]:
        assert inverse_tetrahedral(val) is None


def test_inverse_tetrahedral_negative() -> None:
    assert inverse_tetrahedral(-1) is None


# ---- square_pyramidal known values (A000330) ----

def test_square_pyramidal_golden() -> None:
    expected = [1, 5, 14, 30, 55, 91, 140, 204, 285, 385]
    for i, val in enumerate(expected, start=1):
        assert square_pyramidal(i) == val


def test_square_pyramidal_n1() -> None:
    assert square_pyramidal(1) == 1


def test_square_pyramidal_large() -> None:
    # n=20: 20*21*41/6 = 2870
    assert square_pyramidal(20) == 2870


def test_square_pyramidal_validation() -> None:
    with pytest.raises(ValueError, match="n must be >= 1"):
        square_pyramidal(0)
    with pytest.raises(ValueError, match="n must be >= 1"):
        square_pyramidal(-2)


# ---- is_square_pyramidal ----

def test_is_square_pyramidal_known_true() -> None:
    for val in [1, 5, 14, 30, 55, 91, 140, 204, 285, 385]:
        assert is_square_pyramidal(val) is True


def test_is_square_pyramidal_known_false() -> None:
    for val in [2, 3, 4, 6, 7, 8, 9, 10, 50, 100]:
        assert is_square_pyramidal(val) is False


def test_is_square_pyramidal_zero_and_negative() -> None:
    assert is_square_pyramidal(0) is False
    assert is_square_pyramidal(-1) is False


def test_is_square_pyramidal_round_trip() -> None:
    for n in range(1, 100):
        assert is_square_pyramidal(square_pyramidal(n)) is True


def test_is_square_pyramidal_near_misses() -> None:
    for n in range(2, 20):
        sp = square_pyramidal(n)
        assert is_square_pyramidal(sp - 1) is False
        assert is_square_pyramidal(sp + 1) is False


# ---- inverse_square_pyramidal ----

def test_inverse_square_pyramidal_round_trip() -> None:
    for n in range(1, 100):
        assert inverse_square_pyramidal(square_pyramidal(n)) == n


def test_inverse_square_pyramidal_non_member() -> None:
    for val in [2, 3, 4, 6, 7, 8, 9, 10, 50, 100]:
        assert inverse_square_pyramidal(val) is None


def test_inverse_square_pyramidal_negative() -> None:
    assert inverse_square_pyramidal(-1) is None
