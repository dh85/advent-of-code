from itertools import batched
from pathlib import Path


def is_triangle(sides: list[int] | tuple[int, ...]) -> bool:
    a, b, c = sorted(sides)
    return a + b > c


rows = [
    list(map(int, line.split()))
    for line in Path("day03.txt").read_text().splitlines()
]

# Part 1 — Read horizontally
print(sum(map(is_triangle, rows)))

# Part 2 — Read vertically
print(sum(
    is_triangle(column)
    for group in batched(rows, 3, strict=True)
    for column in zip(*group, strict=True)
))
