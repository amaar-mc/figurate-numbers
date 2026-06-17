# figurate-numbers

<p align="center">
  <img src="assets/logo.png" alt="figurate-numbers logo" width="160">
</p>

Pure-Python library for polygonal and figurate numbers. Zero runtime dependencies.

Provides forward generation, membership testing, and inverse lookup for the full k-gonal family, plus centered hexagonal, star, pronic, and Catalan numbers.

## Install

```bash
pip install figurate-numbers
```

## Quick start

```python
from figurate_numbers import (
    triangular, pentagonal, hexagonal, polygonal,
    is_triangular, is_polygonal,
    inverse_triangular, inverse_polygonal,
)

triangular(10)          # 55
pentagonal(7)           # 70
hexagonal(5)            # 45
polygonal(10, 3)        # 55  (same as triangular)

is_triangular(28)       # True
is_triangular(50)       # False
is_polygonal(70, 5)     # True  (pentagonal)

inverse_triangular(55)  # 10
inverse_polygonal(45, 6)  # 5
```

## API

### Generators

| Function | Formula | OEIS |
|---|---|---|
| `triangular(n)` | n(n+1)/2 | A000217 |
| `square(n)` | n^2 | A000290 |
| `pentagonal(n)` | n(3n-1)/2 | A000326 |
| `hexagonal(n)` | n(2n-1) | A000384 |
| `heptagonal(n)` | n(5n-3)/2 | A000566 |
| `octagonal(n)` | n(3n-2) | A000567 |
| `polygonal(n, k)` | n((k-2)n-(k-4))/2 | |
| `pronic(n)` | n(n+1) | A002378 |
| `centered_hexagonal(n)` | 3n(n-1)+1 | A003215 |
| `star(n)` | 6n(n-1)+1 | A003154 |
| `catalan(n)` | C(2n,n)/(n+1) | A000108 |

All generators require `n >= 1`. `polygonal` additionally requires `k >= 3`.

### Membership

`is_triangular`, `is_square`, `is_pentagonal`, `is_hexagonal`, `is_heptagonal`, `is_octagonal` - test whether an integer belongs to the sequence.

`is_polygonal(m, k)` - general k-gonal membership test. Requires `k >= 3`.

All membership functions use integer arithmetic only (no floats, uses `math.isqrt`).

### Inverse lookup

`inverse_triangular(m)` - returns `n` such that `triangular(n) == m`, or `None`.

`inverse_polygonal(m, k)` - returns `n` such that `polygonal(n, k) == m`, or `None`. Requires `k >= 3`.

## Development

```bash
uv venv .venv
uv pip install -e ".[dev]"
pytest
ruff check .
mypy src
```

## License

MIT
