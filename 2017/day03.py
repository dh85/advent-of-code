from math import isqrt
from pathlib import Path

NEIGHBOURS = (
    -1 - 1j,
    -1j,
    1 - 1j,
    -1,
    1,
    -1 + 1j,
    1j,
    1 + 1j,
)


def spiral_distance(n: int) -> int:
    if n == 1:
        return 0

    ring = (isqrt(n - 1) + 1) // 2
    side = 2 * ring
    corner = (2 * ring + 1) ** 2

    return ring + abs((corner - n) % side - ring)


def first_larger(target: int) -> int:
    values: dict[complex, int] = {0j: 1}

    if target < 1:
        return 1

    position = 0j
    direction = -1j

    while True:
        # Turn left whenever the square to the left is empty.
        if position + direction * 1j not in values:
            direction *= 1j

        position += direction

        value = sum(values.get(position + offset, 0) for offset in NEIGHBOURS)

        if value > target:
            return value

        values[position] = value


def part1(data: str) -> int:
    number = int(data.strip())

    return spiral_distance(number)


def part2(data: str) -> int:
    number = int(data.strip())

    return first_larger(number)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
    print(f"Part 2: {part2(data)}")
