import re
from math import gcd, lcm
from pathlib import Path

type Disc = tuple[int, int, int]


def earliest_time(discs: list[Disc]) -> int:
    time = 0
    period = 1

    for number, positions, start in discs:
        target = (-start - number) % positions

        # Check whether the congruences are compatible.
        common = gcd(period, positions)

        if (target - time) % common:
            raise ValueError("No valid alignment exists")

        # Solve the next congruence using a modular inverse.
        modulus = positions // common

        if modulus > 1:
            offset = (
                (target - time) // common
                * pow(period // common, -1, modulus)
            ) % modulus

            time += period * offset

        period = lcm(period, positions)
        time %= period

    return time


discs: list[Disc] = []

for line in Path("day15.txt").read_text().splitlines():
    number, positions, _, start = map(
        int, re.findall(r"\d+", line)
    )

    discs.append((number, positions, start))

# Part 1
print(earliest_time(discs))

# Part 2
new_disc = (max(disc[0] for disc in discs) + 1, 11, 0)

print(earliest_time([*discs, new_disc]))
