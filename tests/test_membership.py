from __future__ import annotations

import pytest

from figurate_numbers import (
    is_heptagonal,
    is_hexagonal,
    is_octagonal,
    is_pentagonal,
    is_polygonal,
    is_square,
    is_triangular,
)


def test_is_triangular_known_true() -> None:
    assert is_triangular(1) is True
    assert is_triangular(3) is True
    assert is_triangular(6) is True
    assert is_triangular(10) is True
    assert is_triangular(15) is True
    assert is_triangular(21) is True
    assert is_triangular(28) is True
    assert is_triangular(55) is True


def test_is_triangular_known_false() -> None:
    assert is_triangular(2) is False
    assert is_triangular(4) is False
    assert is_triangular(50) is False
    assert is_triangular(100) is False


def test_is_triangular_zero_and_negative() -> None:
    assert is_triangular(0) is False
    assert is_triangular(-1) is False


def test_is_square_known() -> None:
    assert is_square(1) is True
    assert is_square(4) is True
    assert is_square(9) is True
    assert is_square(25) is True
    assert is_square(2) is False
    assert is_square(3) is False
    assert is_square(10) is False


def test_is_pentagonal_known() -> None:
    assert is_pentagonal(1) is True
    assert is_pentagonal(5) is True
    assert is_pentagonal(12) is True
    assert is_pentagonal(22) is True
    assert is_pentagonal(35) is True
    assert is_pentagonal(70) is True
    assert is_pentagonal(2) is False
    assert is_pentagonal(4) is False


def test_is_hexagonal_known() -> None:
    assert is_hexagonal(1) is True
    assert is_hexagonal(6) is True
    assert is_hexagonal(15) is True
    assert is_hexagonal(28) is True
    assert is_hexagonal(45) is True
    assert is_hexagonal(2) is False
    assert is_hexagonal(5) is False


def test_is_heptagonal_known() -> None:
    assert is_heptagonal(1) is True
    assert is_heptagonal(7) is True
    assert is_heptagonal(18) is True
    assert is_heptagonal(34) is True
    assert is_heptagonal(2) is False


def test_is_octagonal_known() -> None:
    assert is_octagonal(1) is True
    assert is_octagonal(8) is True
    assert is_octagonal(21) is True
    assert is_octagonal(40) is True
    assert is_octagonal(2) is False


def test_is_polygonal_k3_matches_triangular() -> None:
    for m in range(100):
        assert is_polygonal(m, 3) == is_triangular(m)


def test_is_polygonal_k4_matches_square() -> None:
    for m in range(100):
        assert is_polygonal(m, 4) == is_square(m)


def test_is_polygonal_invalid_k() -> None:
    with pytest.raises(ValueError, match="k must be >= 3"):
        is_polygonal(10, 2)
