from __future__ import annotations

from figurate_numbers import (
    catalan,
    hexagonal,
    inverse_polygonal,
    inverse_triangular,
    is_hexagonal,
    is_polygonal,
    is_triangular,
    pentagonal,
    polygonal,
    square,
    star,
    triangular,
)


def main() -> None:
    print("=== Generators ===")
    print(f"First 10 triangular numbers: {[triangular(n) for n in range(1, 11)]}")
    print(f"First 10 square numbers: {[square(n) for n in range(1, 11)]}")
    print(f"First 10 pentagonal numbers: {[pentagonal(n) for n in range(1, 11)]}")
    print(f"First 10 hexagonal numbers: {[hexagonal(n) for n in range(1, 11)]}")
    print(f"First 10 star numbers: {[star(n) for n in range(1, 11)]}")
    print(f"First 10 Catalan numbers: {[catalan(n) for n in range(1, 11)]}")
    print()

    print("=== polygonal(n, k) specializations ===")
    print(f"polygonal(5, 6) = {polygonal(5, 6)}  (hexagonal(5) = {hexagonal(5)})")
    print(f"polygonal(10, 3) = {polygonal(10, 3)}  (triangular(10) = {triangular(10)})")
    print()

    print("=== Membership testing ===")
    print(f"is_triangular(28) = {is_triangular(28)}")
    print(f"is_triangular(50) = {is_triangular(50)}")
    print(f"is_triangular(55) = {is_triangular(55)}")
    print(f"is_hexagonal(45) = {is_hexagonal(45)}")
    print(f"is_polygonal(70, 5) = {is_polygonal(70, 5)}")
    print()

    print("=== Inverse lookup ===")
    print(f"inverse_triangular(55) = {inverse_triangular(55)}")
    print(f"inverse_triangular(50) = {inverse_triangular(50)}")
    print(f"inverse_polygonal(45, 6) = {inverse_polygonal(45, 6)}")


if __name__ == "__main__":
    main()
