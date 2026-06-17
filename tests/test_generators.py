from __future__ import annotations

import pytest

from figurate_numbers import (
    catalan,
    centered_hexagonal,
    heptagonal,
    hexagonal,
    octagonal,
    pentagonal,
    polygonal,
    pronic,
    square,
    star,
    triangular,
)


def test_triangular_golden() -> None:
    assert triangular(10) == 55
    assert triangular(1) == 1
    assert triangular(2) == 3
    assert triangular(3) == 6


def test_square_golden() -> None:
    assert square(1) == 1
    assert square(7) == 49
    assert square(10) == 100


def test_pentagonal_golden() -> None:
    assert pentagonal(7) == 70
    assert pentagonal(1) == 1
    assert pentagonal(5) == 35


def test_hexagonal_golden() -> None:
    assert hexagonal(5) == 45
    assert hexagonal(1) == 1
    assert hexagonal(3) == 15


def test_heptagonal_golden() -> None:
    assert heptagonal(1) == 1
    assert heptagonal(4) == 34


def test_octagonal_golden() -> None:
    assert octagonal(1) == 1
    assert octagonal(3) == 21


def test_polygonal_golden() -> None:
    assert polygonal(5, 6) == 45
    assert polygonal(10, 3) == 55


def test_pronic_golden() -> None:
    assert pronic(1) == 2
    assert pronic(5) == 30


def test_centered_hexagonal_golden() -> None:
    assert centered_hexagonal(1) == 1
    assert centered_hexagonal(2) == 7
    assert centered_hexagonal(3) == 19


def test_star_golden() -> None:
    assert star(1) == 1
    assert star(2) == 13
    assert star(3) == 37


def test_catalan_golden() -> None:
    assert catalan(1) == 1
    assert catalan(5) == 42
    assert catalan(6) == 132


def test_polygonal_specializations() -> None:
    for n in range(1, 20):
        assert polygonal(n, 3) == triangular(n)
        assert polygonal(n, 4) == square(n)
        assert polygonal(n, 5) == pentagonal(n)
        assert polygonal(n, 6) == hexagonal(n)
        assert polygonal(n, 7) == heptagonal(n)
        assert polygonal(n, 8) == octagonal(n)


def test_validation_n_zero() -> None:
    with pytest.raises(ValueError, match="n must be >= 1"):
        triangular(0)


def test_validation_n_negative() -> None:
    with pytest.raises(ValueError, match="n must be >= 1"):
        pentagonal(-5)


def test_validation_k_too_small() -> None:
    with pytest.raises(ValueError, match="k must be >= 3"):
        polygonal(5, 2)
