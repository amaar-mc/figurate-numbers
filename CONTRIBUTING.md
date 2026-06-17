# Contributing

## Setup

```bash
git clone https://github.com/amaar-mc/figurate-numbers
cd figurate-numbers
uv venv .venv
uv pip install -e ".[dev]"
```

## Before submitting a PR

```bash
pytest              # all tests must pass
ruff check .        # no lint errors
mypy src            # strict type checking clean
```

## Adding a new figurate sequence

1. Add the generator to `src/figurate_numbers/generators.py` with type annotations and `_validate_n`.
2. Add membership testing to `src/figurate_numbers/membership.py` using integer arithmetic only.
3. Add inverse lookup to `src/figurate_numbers/inverse.py` if closed-form inversion exists.
4. Export from `src/figurate_numbers/__init__.py` and add to `__all__`.
5. Add golden-value tests and at least one Hypothesis property test.
6. Update the API table in `README.md` and `docs/architecture.md`.

## Commit style

`type(scope): description` -- e.g. `feat: add nonagonal generator`.

No Co-authored-by trailers.
