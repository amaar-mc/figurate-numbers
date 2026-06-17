from __future__ import annotations

import pytest

from figurate_numbers import (
    inverse_polygonal,
    inverse_triangular,
    polygonal,
    triangular,
)


def test_inverse_triangular_round_trip() -> None:
    for n in range(1, 50):
        m = triangular(n)
        assert inverse_triangular(m) == n


def test_inverse_triangular_non_member() -> None:
    non_members = [2, 4, 5, 7, 8, 9, 11, 50, 100]
    for m in non_members:
        assert inverse_triangular(m) is None


def test_inverse_triangular_negative() -> None:
    assert inverse_triangular(-1) is None


def test_inverse_polygonal_round_trip() -> None:
    for k in range(3, 13):
        for n in range(1, 30):
            m = polygonal(n, k)
            assert inverse_polygonal(m, k) == n


def test_inverse_polygonal_non_member() -> None:
    # 2 is not triangular (k=3)
    assert inverse_polygonal(2, 3) is None
    # 7 is not pentagonal (k=5)
    assert inverse_polygonal(7, 5) is None


def test_inverse_polygonal_negative() -> None:
    assert inverse_polygonal(-1, 3) is None


def test_inverse_polygonal_invalid_k() -> None:
    with pytest.raises(ValueError, match="k must be >= 3"):
        inverse_polygonal(10, 2)
