from itertools import combinations
from pathlib import Path


def divisible_result(row: list[int]) -> int:
    for a, b in combinations(sorted(row, reverse=True), 2):
        if a % b == 0:
            return a // b

    raise ValueError("No evenly divisible pair found")


def part1(data: str) -> int:
    rows = [list(map(int, line.split())) for line in data.splitlines()]

    return sum(max(row) - min(row) for row in rows)


def part2(data: str) -> int:
    rows = [list(map(int, line.split())) for line in data.splitlines()]

    return sum(map(divisible_result, rows))


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
