from math import isqrt
from pathlib import Path


def character_at(seed: str, index: int) -> str:
    seed_length = len(seed)

    while index >= seed_length:
        offset = index - seed_length

        step = (isqrt(8 * offset + 1) + 1) // 2

        previous_length = seed_length + step * (step - 1) // 2
        position = index - previous_length

        index = 2 * step - 2 - position

    return seed[index]


def password(seed: str, start: int, length: int) -> str:
    return "".join(
        character_at(seed, index)
        for index in range(start - 1, start - 1 + length)
    )


parameters = dict(
    line.split(": ", 1)
    for line in Path("day08.txt").read_text().splitlines()
)

seed = parameters["Seed"]
start = int(parameters["Password start"])
length = int(parameters["Password length"])

# Part 1
print(password(seed, start, length))

# Part 2
print(password(seed, start + 100_000_000_000_000, length))
