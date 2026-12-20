from collections import Counter
from itertools import combinations_with_replacement
from pathlib import Path


def count_passwords(lower: int, upper: int) -> tuple[int, int]:
    part1 = 0
    part2 = 0

    for digits in combinations_with_replacement("123456789", 6):
        password = int("".join(digits))

        if not lower <= password <= upper:
            continue

        counts = Counter(digits).values()

        if any(count >= 2 for count in counts):
            part1 += 1

        if 2 in counts:
            part2 += 1

    return part1, part2


def solve(data: str) -> tuple[int, int]:
    lower, upper = map(
        int,
        data.strip().split("-"),
    )

    part1, part2 = count_passwords(lower, upper)

    return part1, part2


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    answer1, answer2 = solve(data)
    print(f"Part 1: {answer1}")
    print(f"Part 2: {answer2}")
