# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-06-17

### Added

- Generator functions: `triangular`, `square`, `pentagonal`, `hexagonal`, `heptagonal`, `octagonal`, `polygonal`, `pronic`, `centered_hexagonal`, `star`, `catalan`
- General k-gonal generator `polygonal(n, k)` for any `k >= 3`
- Membership testing: `is_triangular`, `is_square`, `is_pentagonal`, `is_hexagonal`, `is_heptagonal`, `is_octagonal`, `is_polygonal`
- Inverse lookup: `inverse_triangular`, `inverse_polygonal`
- All operations use pure integer arithmetic (no floats)
- Zero runtime dependencies
- Full type annotations and `py.typed` marker
- Hypothesis-based property tests

[0.1.0]: https://github.com/amaar-mc/figurate-numbers/releases/tag/v0.1.0
