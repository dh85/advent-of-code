from itertools import combinations
from pathlib import Path


def divisible_result(row: list[int]) -> int:
    for a, b in combinations(sorted(row, reverse=True), 2):
        if a % b == 0:
            return a // b

    raise ValueError("No evenly divisible pair found")


rows = [
    list(map(int, line.split()))
    for line in Path("day02.txt").read_text().splitlines()
]

# Part 1
print(sum(max(row) - min(row) for row in rows))

# Part 2
print(sum(map(divisible_result, rows)))
