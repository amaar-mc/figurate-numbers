from __future__ import annotations

from math import isqrt


def _is_perfect_square(n: int) -> bool:
    if n < 0:
        return False
    r = isqrt(n)
    return r * r == n


def is_triangular(m: int) -> bool:
    if m <= 0:
        return False
    # m is triangular iff 8*m + 1 is a perfect square
    return _is_perfect_square(8 * m + 1)


def is_square(m: int) -> bool:
    if m <= 0:
        return False
    return _is_perfect_square(m)


def is_polygonal(m: int, k: int) -> bool:
    if k < 3:
        raise ValueError(f"k must be >= 3, got {k}")
    if m <= 0:
        return False
    # P(n,k) = n*((k-2)*n - (k-4))/2
    # (k-2)*n^2 - (k-4)*n - 2*m = 0
    # discriminant D = (k-4)^2 + 8*(k-2)*m
    # n = ((k-4) + sqrt(D)) / (2*(k-2))
    d = (k - 4) ** 2 + 8 * (k - 2) * m
    if d < 0:
        return False
    r = isqrt(d)
    if r * r != d:
        return False
    numerator = (k - 4) + r
    denom = 2 * (k - 2)
    if numerator <= 0 or numerator % denom != 0:
        return False
    n = numerator // denom
    return n >= 1


def is_pentagonal(m: int) -> bool:
    return is_polygonal(m, 5)


def is_hexagonal(m: int) -> bool:
    return is_polygonal(m, 6)


def is_heptagonal(m: int) -> bool:
    return is_polygonal(m, 7)


def is_octagonal(m: int) -> bool:
    return is_polygonal(m, 8)
