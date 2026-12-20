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


lower, upper = map(
    int,
    Path("day04.txt").read_text().strip().split("-"),
)

part1, part2 = count_passwords(lower, upper)

print(part1)
print(part2)
