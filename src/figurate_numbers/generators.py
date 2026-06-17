from __future__ import annotations

from math import comb


def _validate_n(n: int) -> None:
    if n < 1:
        raise ValueError(f"n must be >= 1, got {n}")


def _validate_k(k: int) -> None:
    if k < 3:
        raise ValueError(f"k must be >= 3, got {k}")


def _validate_sides(sides: int) -> None:
    if sides < 3:
        raise ValueError(f"sides must be >= 3, got {sides}")


def triangular(n: int) -> int:
    _validate_n(n)
    return n * (n + 1) // 2


def square(n: int) -> int:
    _validate_n(n)
    return n * n


def pentagonal(n: int) -> int:
    _validate_n(n)
    return n * (3 * n - 1) // 2


def hexagonal(n: int) -> int:
    _validate_n(n)
    return n * (2 * n - 1)


def heptagonal(n: int) -> int:
    _validate_n(n)
    return n * (5 * n - 3) // 2


def octagonal(n: int) -> int:
    _validate_n(n)
    return n * (3 * n - 2)


def polygonal(n: int, k: int) -> int:
    _validate_n(n)
    _validate_k(k)
    return n * ((k - 2) * n - (k - 4)) // 2


def pronic(n: int) -> int:
    _validate_n(n)
    return n * (n + 1)


def centered_hexagonal(n: int) -> int:
    _validate_n(n)
    return 3 * n * (n - 1) + 1


def star(n: int) -> int:
    _validate_n(n)
    return 6 * n * (n - 1) + 1


def catalan(n: int) -> int:
    _validate_n(n)
    return comb(2 * n, n) // (n + 1)


def tetrahedral(n: int) -> int:
    # A000292: n*(n+1)*(n+2)/6
    _validate_n(n)
    return n * (n + 1) * (n + 2) // 6


def square_pyramidal(n: int) -> int:
    # A000330: n*(n+1)*(2*n+1)/6
    _validate_n(n)
    return n * (n + 1) * (2 * n + 1) // 6


def centered_polygonal(sides: int, n: int) -> int:
    # A general centered s-gonal number: (sides * n * (n-1)) / 2 + 1
    # sides=3: centered triangular (A005448); sides=4: centered square (A001844);
    # sides=6: centered hexagonal (A003215), equal to centered_hexagonal(n).
    _validate_sides(sides)
    _validate_n(n)
    return sides * n * (n - 1) // 2 + 1
