from __future__ import annotations

from hypothesis import given
from hypothesis import strategies as st

from figurate_numbers import (
    catalan,
    hexagonal,
    inverse_polygonal,
    inverse_triangular,
    is_hexagonal,
    is_polygonal,
    is_triangular,
    pentagonal,
    polygonal,
    square,
    triangular,
)


@given(n=st.integers(min_value=1, max_value=500))
def test_triangular_is_triangular(n: int) -> None:
    assert is_triangular(triangular(n)) is True


@given(n=st.integers(min_value=1, max_value=500))
def test_inverse_triangular_round_trip(n: int) -> None:
    assert inverse_triangular(triangular(n)) == n


@given(n=st.integers(min_value=1, max_value=200), k=st.integers(min_value=3, max_value=12))
def test_polygonal_membership(n: int, k: int) -> None:
    assert is_polygonal(polygonal(n, k), k) is True


@given(n=st.integers(min_value=1, max_value=200), k=st.integers(min_value=3, max_value=12))
def test_inverse_polygonal_round_trip(n: int, k: int) -> None:
    assert inverse_polygonal(polygonal(n, k), k) == n


@given(n=st.integers(min_value=1, max_value=200))
def test_polygonal_k3_equals_triangular(n: int) -> None:
    assert polygonal(n, 3) == triangular(n)


@given(n=st.integers(min_value=1, max_value=200))
def test_polygonal_k4_equals_square(n: int) -> None:
    assert polygonal(n, 4) == square(n)


@given(n=st.integers(min_value=1, max_value=200))
def test_hexagonal_is_also_triangular(n: int) -> None:
    # Every hexagonal number is also triangular (H_n = T_{2n-1})
    assert is_triangular(hexagonal(n)) is True


@given(n=st.integers(min_value=1, max_value=200))
def test_hexagonal_matches_polygonal(n: int) -> None:
    assert polygonal(n, 6) == hexagonal(n)


@given(n=st.integers(min_value=1, max_value=200))
def test_pentagonal_matches_polygonal(n: int) -> None:
    assert polygonal(n, 5) == pentagonal(n)


@given(n=st.integers(min_value=1, max_value=200))
def test_hexagonal_is_polygonal_k6(n: int) -> None:
    assert is_polygonal(hexagonal(n), 6) is True
    assert is_hexagonal(hexagonal(n)) is True


@given(m=st.integers(min_value=0, max_value=10000))
def test_non_triangular_inverse_returns_none(m: int) -> None:
    # If m is NOT triangular, inverse must return None
    if not is_triangular(m):
        assert inverse_triangular(m) is None


@given(n=st.integers(min_value=1, max_value=100))
def test_catalan_positive(n: int) -> None:
    assert catalan(n) > 0


@given(n=st.integers(min_value=1, max_value=50))
def test_catalan_monotone(n: int) -> None:
    assert catalan(n + 1) > catalan(n)
