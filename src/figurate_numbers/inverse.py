from __future__ import annotations

from math import isqrt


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
