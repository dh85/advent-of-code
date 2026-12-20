from math import isqrt
from pathlib import Path

NEIGHBOURS = (
    -1 - 1j, -1j, 1 - 1j,
    -1,            1,
    -1 + 1j,  1j, 1 + 1j,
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

        value = sum(
            values.get(position + offset, 0)
            for offset in NEIGHBOURS
        )

        if value > target:
            return value

        values[position] = value


number = int(Path("day03.txt").read_text().strip())

# Part 1
print(spiral_distance(number))

# Part 2
print(first_larger(number))
