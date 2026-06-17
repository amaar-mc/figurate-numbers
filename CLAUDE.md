# figurate-numbers

Pure-Python figurate number library. Zero runtime dependencies.

## Stack

- Python 3.10+, uv, hatchling
- pytest + hypothesis for tests
- ruff for lint (line-length=100)
- mypy strict

## Commands

```bash
uv pip install -e ".[dev]"
pytest -q
ruff check .
mypy src
uv build
```

## Layout

```
src/figurate_numbers/   -- library source
tests/                  -- pytest + hypothesis tests
examples/               -- usage examples
docs/                   -- architecture and charter
```

## Conventions

- All generators: `n >= 1`, raise ValueError otherwise
- `polygonal(n, k)`: additionally requires `k >= 3`
- Membership and inverse functions: return False / None for out-of-domain inputs (no exceptions)
- Integer arithmetic only -- no floats anywhere
- `from __future__ import annotations` in every module
- Commits: `type(scope): description`
