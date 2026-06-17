from __future__ import annotations

from figurate_numbers.generators import (
    catalan,
    centered_hexagonal,
    heptagonal,
    hexagonal,
    octagonal,
    pentagonal,
    polygonal,
    pronic,
    square,
    star,
    triangular,
)
from figurate_numbers.inverse import inverse_polygonal, inverse_triangular
from figurate_numbers.membership import (
    is_heptagonal,
    is_hexagonal,
    is_octagonal,
    is_pentagonal,
    is_polygonal,
    is_square,
    is_triangular,
)

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "catalan",
    "centered_hexagonal",
    "heptagonal",
    "hexagonal",
    "inverse_polygonal",
    "inverse_triangular",
    "is_heptagonal",
    "is_hexagonal",
    "is_octagonal",
    "is_pentagonal",
    "is_polygonal",
    "is_square",
    "is_triangular",
    "octagonal",
    "pentagonal",
    "polygonal",
    "pronic",
    "square",
    "star",
    "triangular",
]
