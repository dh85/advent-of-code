from itertools import product
from pathlib import Path

type Point = tuple[int, int, int, int]

OFFSETS: list[Point] = [
    (a, b, c, d)
    for a, b, c, d in product(range(-3, 4), repeat=4)
    if 0 < abs(a) + abs(b) + abs(c) + abs(d) <= 3
]


def parse_input(data: str) -> set[Point]:
    points: set[Point] = set()

    for line in data.strip().splitlines():
        x, y, z, w = map(int, line.split(","))
        points.add((x, y, z, w))

    return points


def count_constellations(points: set[Point]) -> int:
    remaining = points.copy()
    constellations = 0

    while remaining:
        stack = [remaining.pop()]
        constellations += 1

        while stack:
            x, y, z, w = stack.pop()

            for dx, dy, dz, dw in OFFSETS:
                neighbour = (
                    x + dx,
                    y + dy,
                    z + dz,
                    w + dw,
                )

                if neighbour in remaining:
                    remaining.remove(neighbour)
                    stack.append(neighbour)

    return constellations


def part1(data: str) -> int:
    points = parse_input(data)

    return count_constellations(points)


if __name__ == "__main__":
    data = Path(__file__).with_suffix(".txt").read_text()
    print(f"Part 1: {part1(data)}")
