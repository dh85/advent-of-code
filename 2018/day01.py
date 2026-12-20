from itertools import cycle
from pathlib import Path


def first_repeated_frequency(changes: list[int]) -> int:
    frequency = 0
    seen = {0}

    for change in cycle(changes):
        frequency += change

        if frequency in seen:
            return frequency

        seen.add(frequency)

    raise ValueError("No repeated frequency found")


changes = list(map(int, Path("day01.txt").read_text().split()))

# Part 1
print(sum(changes))

# Part 2
print(first_repeated_frequency(changes))
