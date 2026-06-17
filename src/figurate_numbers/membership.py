from __future__ import annotations

from math import isqrt


def _is_perfect_square(n: int) -> bool:
    if n < 0:
        return False
    r = isqrt(n)
    return r * r == n


def _icbrt(n: int) -> int:
    # Integer cube root: largest r such that r**3 <= n (n >= 0).
    if n == 0:
        return 0
    # Start from float estimate and correct by one step in each direction.
    approx: float = n ** (1.0 / 3.0)
    r: int = round(approx)
    # Clamp away from float rounding errors at large values.
    while r > 0 and r * r * r > n:
        r -= 1
    while (r + 1) * (r + 1) * (r + 1) <= n:
        r += 1
    return r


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


def is_tetrahedral(m: int) -> bool:
    # tetrahedral(n) = n*(n+1)*(n+2)/6; test by approximating n via cube root then verifying.
    if m <= 0:
        return False
    # 6*m = n*(n+1)*(n+2); n is close to (6*m)^(1/3).
    r = _icbrt(6 * m)
    for candidate in (r - 1, r, r + 1):
        if candidate >= 1 and candidate * (candidate + 1) * (candidate + 2) == 6 * m:
            return True
    return False


def is_square_pyramidal(m: int) -> bool:
    # square_pyramidal(n) = n*(n+1)*(2*n+1)/6; test via cube root approximation.
    if m <= 0:
        return False
    # 6*m = n*(n+1)*(2*n+1); leading term is 2*n^3, so n ~ (3*m)^(1/3).
    r = _icbrt(3 * m)
    for candidate in (r - 1, r, r + 1, r + 2):
        if candidate >= 1 and candidate * (candidate + 1) * (2 * candidate + 1) == 6 * m:
            return True
    return False


def is_centered_polygonal(sides: int, m: int) -> bool:
    # centered_polygonal(sides, n) = sides*n*(n-1)/2 + 1
    # => sides*n*(n-1) = 2*(m-1)
    # => sides*n^2 - sides*n - 2*(m-1) = 0
    # => n = (sides + sqrt(sides^2 + 8*sides*(m-1))) / (2*sides)
    if sides < 3:
        raise ValueError(f"sides must be >= 3, got {sides}")
    if m <= 0:
        return False
    if m == 1:
        return True  # n=1 gives 1 for all sides >= 3
    val = sides * sides + 8 * sides * (m - 1)
    if val < 0:
        return False
    r = isqrt(val)
    if r * r != val:
        return False
    numerator = sides + r
    denom = 2 * sides
    if numerator <= 0 or numerator % denom != 0:
        return False
    n = numerator // denom
    return n >= 1
