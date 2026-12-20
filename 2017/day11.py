from pathlib import Path

DIRECTIONS = {
    "n":  (0, 1, -1),
    "ne": (1, 0, -1),
    "se": (1, -1, 0),
    "s":  (0, -1, 1),
    "sw": (-1, 0, 1),
    "nw": (-1, 1, 0),
}


def hex_distance(steps: list[str]) -> tuple[int, int]:
    x = y = z = 0
    furthest = 0

    for step in steps:
        dx, dy, dz = DIRECTIONS[step]
        x += dx
        y += dy
        z += dz

        furthest = max(furthest, abs(x), abs(y), abs(z))

    return max(abs(x), abs(y), abs(z)), furthest


steps = Path("day11.txt").read_text().strip().split(",")

part1, part2 = hex_distance(steps)

print(part1)
print(part2)
