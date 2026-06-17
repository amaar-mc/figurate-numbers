# Architecture

## Module layout

```
src/figurate_numbers/
    __init__.py      -- public API surface, re-exports everything
    generators.py    -- forward computation: f(n) -> int
    membership.py    -- membership: is_f(m) -> bool
    inverse.py       -- inverse lookup: inverse_f(m) -> int | None
    py.typed         -- PEP 561 marker
```

## Formulas and OEIS references

### Polygonal (k-gonal) family

The general formula for the nth k-gonal number is:

    P(n, k) = n * ((k-2)*n - (k-4)) / 2

Specializations:

| k | Name | Formula | OEIS |
|---|---|---|---|
| 3 | Triangular | n(n+1)/2 | A000217 |
| 4 | Square | n^2 | A000290 |
| 5 | Pentagonal | n(3n-1)/2 | A000326 |
| 6 | Hexagonal | n(2n-1) | A000384 |
| 7 | Heptagonal | n(5n-3)/2 | A000566 |
| 8 | Octagonal | n(3n-2) | A000567 |

### Other sequences

| Name | Formula | OEIS |
|---|---|---|
| Pronic | n(n+1) | A002378 |
| Centered hexagonal | 3n(n-1)+1 | A003215 |
| Star | 6n(n-1)+1 | A003154 |
| Catalan | C(2n,n)/(n+1) | A000108 |

## Membership testing method

Membership uses the closed-form quadratic inversion of P(n,k):

    P(n,k) = m
    (k-2)*n^2 - (k-4)*n - 2*m = 0

    discriminant D = (k-4)^2 + 8*(k-2)*m
    n = ((k-4) + sqrt(D)) / (2*(k-2))

m is a k-gonal number iff:
1. D is a perfect square (checked with `math.isqrt`, no floats)
2. The positive root `n` is a positive integer

For triangular (k=3): reduces to checking that 8m+1 is a perfect square.
For square (k=4): reduces to checking that m is a perfect square.

## Integer-only arithmetic

All operations use Python's arbitrary-precision integers and `math.isqrt`. No `math.sqrt`, no floats, no rounding. This ensures correctness for arbitrarily large inputs.

## Domain

All generators are defined for n >= 1 (1-indexed). n=0 raises ValueError.
Membership functions return False for m <= 0 (no figurate sequence contains 0 in this library).
