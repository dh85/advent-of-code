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
        character_at(seed, index) for index in range(start - 1, start - 1 + length)
    )


def parse_parameters(data: str) -> tuple[str, int, int]:
    parameters = dict(line.split(": ", 1) for line in data.splitlines())

    seed = parameters["Seed"]

    start = int(parameters["Password start"])

    length = int(parameters["Password length"])

    return seed, start, length


def part1(data: str) -> str:
    seed, start, length = parse_parameters(data)

    return password(seed, start, length)


def part2(data: str) -> str:
    seed, start, length = parse_parameters(data)

    return password(seed, start + 100000000000000, length)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
