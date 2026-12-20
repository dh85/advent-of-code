from math import prod
from pathlib import Path


def count_trees(rows: list[str], right: int, down: int) -> int:
    width = len(rows[0])

    return sum(
        rows[y][(y // down * right) % width] == "#"
        for y in range(down, len(rows), down)
    )


def part1(data: str) -> int:
    return count_trees(data.splitlines(), right=3, down=1)


def part2(data: str) -> int:
    rows = data.splitlines()
    slopes = [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]

    return prod(count_trees(rows, right, down) for right, down in slopes)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
