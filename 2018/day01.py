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


def part1(data: str) -> int:
    changes = list(map(int, data.split()))

    return sum(changes)


def part2(data: str) -> int:
    changes = list(map(int, data.split()))

    return first_repeated_frequency(changes)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
