from itertools import batched
from pathlib import Path


def is_triangle(sides: list[int] | tuple[int, ...]) -> bool:
    a, b, c = sorted(sides)
    return a + b > c


def part1(data: str) -> int:
    rows = [list(map(int, line.split())) for line in data.splitlines()]

    return sum(map(is_triangle, rows))


def part2(data: str) -> int:
    rows = [list(map(int, line.split())) for line in data.splitlines()]

    return sum(
        is_triangle(column)
        for group in batched(rows, 3, strict=True)
        for column in zip(*group, strict=True)
    )


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
