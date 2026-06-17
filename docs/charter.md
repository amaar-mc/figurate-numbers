# Project Charter

## Purpose

figurate-numbers provides a minimal, zero-dependency Python library for computing figurate (polygonal) numbers. It targets number-theory researchers, educators, and anyone working with OEIS sequences who wants correct, fast, pure-Python implementations.

## Scope

In scope:
- Forward generation: given index n, compute the nth term of a figurate sequence
- Membership testing: given an integer m, determine if it belongs to a figurate sequence
- Inverse lookup: given a figurate number m, recover its index n
- The k-gonal family for all k >= 3, plus selected non-polygonal figurate sequences (centered hexagonal, star, pronic, Catalan)

Out of scope:
- Arbitrary-precision arithmetic beyond Python's built-in int
- GPU or native-extension acceleration
- Sequence enumeration / lazy iterators (may be added in a future release)
- 3D figurate numbers (tetrahedral, pyramidal) in v0.1

## Design principles

- Zero runtime dependencies
- Pure integer arithmetic everywhere (no floats, no rounding errors)
- Strict typing with mypy strict mode
- n >= 1 domain (1-indexed, matching mathematical convention)
