import re
from collections.abc import Iterator
from itertools import combinations, pairwise
from math import prod
from pathlib import Path

TEASPOONS = 100

CALORIES = 500


def allocations(total: int, count: int) -> Iterator[tuple[int, ...]]:
    end = total + count - 1

    for cuts in combinations(range(end), count - 1):
        yield tuple(b - a - 1 for a, b in pairwise((-1, *cuts, end)))


def solve(data: str) -> tuple[int, int]:
    ingredients = [
        tuple(map(int, re.findall(r"-?\d+", line))) for line in data.splitlines()
    ]

    properties = tuple(zip(*ingredients, strict=True))

    part1 = 0

    part2 = 0

    for amounts in allocations(TEASPOONS, len(ingredients)):
        totals = [
            sum(amount * value for amount, value in zip(amounts, prop, strict=True))
            for prop in properties
        ]

        score = prod(max(0, value) for value in totals[:-1])

        # Part 1: Unrestricted score.
        part1 = max(part1, score)

        # Part 2: Exactly 500 calories.
        if totals[-1] == CALORIES:
            part2 = max(part2, score)

    return part1, part2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
