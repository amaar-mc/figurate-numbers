from __future__ import annotations

from math import isqrt


def _icbrt(n: int) -> int:
    # Integer cube root: largest r such that r**3 <= n (n >= 0).
    if n == 0:
        return 0
    approx: float = n ** (1.0 / 3.0)
    r: int = round(approx)
    while r > 0 and r * r * r > n:
        r -= 1
    while (r + 1) * (r + 1) * (r + 1) <= n:
        r += 1
    return r


def inverse_triangular(m: int) -> int | None:
    if m < 0:
        return None
    # 8*m+1 must be a perfect square
    d = 8 * m + 1
    r = isqrt(d)
    if r * r != d:
        return None
    # n = (-1 + r) / 2
    numerator = r - 1
    if numerator <= 0 or numerator % 2 != 0:
        # m==0 case: n would be 0 which is < 1; triangular starts at n=1
        return None
    n = numerator // 2
    if n < 1:
        return None
    return n


def inverse_polygonal(m: int, k: int) -> int | None:
    if k < 3:
        raise ValueError(f"k must be >= 3, got {k}")
    if m < 0:
        return None
    d = (k - 4) ** 2 + 8 * (k - 2) * m
    r = isqrt(d)
    if r * r != d:
        return None
    numerator = (k - 4) + r
    denom = 2 * (k - 2)
    if numerator <= 0 or numerator % denom != 0:
        return None
    n = numerator // denom
    if n < 1:
        return None
    return n


def inverse_tetrahedral(m: int) -> int | None:
    # Returns n such that tetrahedral(n) == m, or None.
    if m < 0:
        return None
    if m == 0:
        return None
    r = _icbrt(6 * m)
    for candidate in (r - 1, r, r + 1):
        if candidate >= 1 and candidate * (candidate + 1) * (candidate + 2) == 6 * m:
            return candidate
    return None


def inverse_square_pyramidal(m: int) -> int | None:
    # Returns n such that square_pyramidal(n) == m, or None.
    if m < 0:
        return None
    if m == 0:
        return None
    r = _icbrt(3 * m)
    for candidate in (r - 1, r, r + 1, r + 2):
        if candidate >= 1 and candidate * (candidate + 1) * (2 * candidate + 1) == 6 * m:
            return candidate
    return None
